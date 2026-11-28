// JSON save slots in Application.persistentDataPath. Data = any [System.Serializable] class.
// JsonUtility skips Dictionary and properties; use public fields or [SerializeField] lists.
// Call: SaveSystem.Save(data); if (SaveSystem.TryLoad(out MySave data)) { ... }
using System.IO;
using UnityEngine;

public static class SaveSystem
{
    public static void Save<T>(T data, string slot = "save")
    {
        string path = PathFor(slot), temp = path + ".tmp";
        File.WriteAllText(temp, JsonUtility.ToJson(data, true));
        // write-then-swap: a crash mid-save can't corrupt the existing file
        // shortcut: File.Replace isn't available on WebGL; use PlayerPrefs there
        if (File.Exists(path)) File.Replace(temp, path, path + ".bak");
        else File.Move(temp, path);
    }

    public static bool TryLoad<T>(out T data, string slot = "save") where T : class, new()
    {
        data = new T();
        string path = PathFor(slot);
        if (!File.Exists(path)) return false;
        try
        {
            JsonUtility.FromJsonOverwrite(File.ReadAllText(path), data);
            return true;
        }
        catch (System.ArgumentException e) // corrupted JSON: keep defaults, keep the file for inspection
        {
            Debug.LogWarning($"Save '{slot}' is unreadable, using defaults: {e.Message}");
            data = new T();
            return false;
        }
    }

    public static void Delete(string slot = "save") => File.Delete(PathFor(slot));

    static string PathFor(string slot) => Path.Combine(Application.persistentDataPath, slot + ".json");
}
