// Minimal Unity API surface used by assets/templates, so CI can compile them without Unity.
// Signatures mirror Unity 6.x; bodies are dummies. Test-only.
#pragma warning disable CS0067, CS0649
using System;
using System.Collections;

namespace UnityEngine
{
    public class Object
    {
        public string name;
        public static implicit operator bool(Object o) => o != null;
        public static void Destroy(Object o) { }
        public static void DontDestroyOnLoad(Object o) { }
    }
    public class Component : Object
    {
        public GameObject gameObject;
        public Transform transform;
        public T GetComponent<T>() => default;
    }
    public class Behaviour : Component { public bool enabled; }
    public class YieldInstruction { }
    public class Coroutine : YieldInstruction { }
    public class AsyncOperation : YieldInstruction { }
    public class MonoBehaviour : Behaviour
    {
        public Coroutine StartCoroutine(IEnumerator r) => null;
        public void StopCoroutine(Coroutine c) { }
    }
    public class ScriptableObject : Object { }
    public sealed class GameObject : Object
    {
        public bool activeSelf;
        public void SetActive(bool v) { }
        public T AddComponent<T>() where T : Component => default;
    }
    public class Transform : Component { public Vector3 position; public Vector3 lossyScale; }
    public struct Vector2
    {
        public float x, y;
        public Vector2(float x, float y) { this.x = x; this.y = y; }
        public static Vector2 operator *(Vector2 a, float d) => a;
        public static implicit operator Vector3(Vector2 v) => default;
    }
    public struct Vector3
    {
        public float x, y, z;
        public Vector3(float x, float y, float z) { this.x = x; this.y = y; this.z = z; }
        public static Vector3 right => default;
        public static Vector3 operator +(Vector3 a, Vector3 b) => a;
        public static Vector3 operator -(Vector3 a, Vector3 b) => a;
        public static Vector3 operator *(Vector3 a, float d) => a;
        public static implicit operator Vector2(Vector3 v) => default;
    }
    public struct Bounds { public Vector3 size; }
    public struct LayerMask { public static implicit operator int(LayerMask m) => 0; }
    public static class Mathf
    {
        public static float Lerp(float a, float b, float t) => a;
        public static float Abs(float f) => f;
        public static float Sign(float f) => f;
    }
    public static class Time { public static float deltaTime, unscaledDeltaTime; public static int frameCount; }
    public static class Debug
    {
        public static void LogWarning(object m) { }
        public static void LogError(object m, Object context) { }
    }
    public static class Application { public static string persistentDataPath; }
    public static class JsonUtility
    {
        public static string ToJson(object o, bool pretty) => "";
        public static void FromJsonOverwrite(string json, object o) { }
    }
    public class Collider2D : Behaviour { }
    public sealed class Rigidbody2D : Component { public Vector2 linearVelocity; public float gravityScale; }
    public static class Physics2D
    {
        public static Collider2D OverlapBox(Vector2 point, Vector2 size, float angle, int layerMask) => null;
    }
    public static class Gizmos { public static void DrawWireCube(Vector3 c, Vector3 s) { } }
    public class Camera : Behaviour { public static Camera main; }
    public class Sprite : Object { public Bounds bounds; }
    public class SpriteRenderer : Component { public Sprite sprite; }
    public class AudioClip : Object { }
    public sealed class AudioSource : Behaviour
    {
        public AudioClip clip; public bool loop, playOnAwake; public float volume;
        public void Play() { } public void Stop() { }
        public void PlayOneShot(AudioClip c, float v) { }
    }
    public sealed class CanvasGroup : Behaviour { public float alpha; public bool blocksRaycasts; }

    public enum RuntimeInitializeLoadType { SubsystemRegistration }
    [AttributeUsage(AttributeTargets.Method)] public class RuntimeInitializeOnLoadMethodAttribute : Attribute
    { public RuntimeInitializeOnLoadMethodAttribute(RuntimeInitializeLoadType t) { } }
    [AttributeUsage(AttributeTargets.Field)] public class SerializeField : Attribute { }
    [AttributeUsage(AttributeTargets.Class)] public class RequireComponent : Attribute { public RequireComponent(Type t) { } }
    [AttributeUsage(AttributeTargets.Field)] public class RangeAttribute : Attribute { public RangeAttribute(float a, float b) { } }
    [AttributeUsage(AttributeTargets.Field)] public class TextAreaAttribute : Attribute { public TextAreaAttribute(int a, int b) { } }
    [AttributeUsage(AttributeTargets.Class)] public class CreateAssetMenuAttribute : Attribute { public string menuName; }
}

namespace UnityEngine.SceneManagement
{
    public static class SceneManager { public static AsyncOperation LoadSceneAsync(string name) => null; }
}

namespace UnityEngine.InputSystem
{
    public class InputAction
    {
        public T ReadValue<T>() where T : struct => default;
        public bool WasPressedThisFrame() => false;
        public bool WasReleasedThisFrame() => false;
        public void Enable() { }
    }
    public class InputActionAsset : ScriptableObject
    {
        public InputAction FindAction(string nameOrId, bool throwIfNotFound = false) => null;
    }
    public class InputActionReference : ScriptableObject { public InputAction action; }
    public static class InputSystem { public static InputActionAsset actions; }
}

namespace TMPro
{
    public class TMP_TextInfo { public int characterCount; }
    public class TMP_Text : UnityEngine.Behaviour
    {
        public string text; public int maxVisibleCharacters; public TMP_TextInfo textInfo;
        public void ForceMeshUpdate() { }
    }
}
