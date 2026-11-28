// Persistent fade-to-black scene loader. Works while paused (unscaled time).
// Setup: a ROOT Canvas (Sort Order 100) with a full-screen black Image, plus this script and a CanvasGroup.
// Call: SceneFader.Instance.LoadScene("Level2");
using System.Collections;
using UnityEngine;
using UnityEngine.SceneManagement;

[RequireComponent(typeof(CanvasGroup))]
public class SceneFader : MonoBehaviour
{
    public static SceneFader Instance { get; private set; }

    [SerializeField] float fadeDuration = 0.4f;

    CanvasGroup group;
    bool busy;

    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
    static void ResetStatics() => Instance = null; // Unity 6.6 default: no domain reload on Play

    void Awake()
    {
        if (Instance != null) { Destroy(gameObject); return; }
        Instance = this;
        DontDestroyOnLoad(gameObject);
        group = GetComponent<CanvasGroup>();
        group.alpha = 0f;
        group.blocksRaycasts = false;
    }

    public void LoadScene(string sceneName)
    {
        if (!busy) StartCoroutine(FadeAndLoad(sceneName));
    }

    IEnumerator FadeAndLoad(string sceneName)
    {
        busy = true;
        group.blocksRaycasts = true; // block clicks during the transition
        yield return Fade(1f);
        yield return SceneManager.LoadSceneAsync(sceneName);
        yield return Fade(0f);
        group.blocksRaycasts = false;
        busy = false;
    }

    IEnumerator Fade(float target)
    {
        float start = group.alpha;
        for (float t = 0f; t < fadeDuration; t += Time.unscaledDeltaTime)
        {
            group.alpha = Mathf.Lerp(start, target, t / fadeDuration);
            yield return null;
        }
        group.alpha = target;
    }
}
