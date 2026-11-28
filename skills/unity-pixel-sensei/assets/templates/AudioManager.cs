// Persistent music with crossfade + one-shot SFX. Put on a ROOT GameObject in your first scene.
// Call: AudioManager.Instance.PlayMusic(clip); AudioManager.Instance.PlaySfx(jumpClip);
using System.Collections;
using UnityEngine;

public class AudioManager : MonoBehaviour
{
    public static AudioManager Instance { get; private set; }

    [SerializeField] float crossfadeDuration = 1f;
    [SerializeField, Range(0f, 1f)] float musicVolume = 0.7f;

    AudioSource[] music; // two sources so one fades out while the other fades in
    AudioSource sfx;
    int active;
    Coroutine fade;

    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
    static void ResetStatics() => Instance = null;

    void Awake()
    {
        if (Instance != null) { Destroy(gameObject); return; }
        Instance = this;
        DontDestroyOnLoad(gameObject);
        music = new[] { NewSource(true), NewSource(true) };
        sfx = NewSource(false);
    }

    public void PlayMusic(AudioClip clip)
    {
        if (clip == null || music[active].clip == clip) return;
        if (fade != null) StopCoroutine(fade);
        fade = StartCoroutine(Crossfade(clip));
    }

    public void PlaySfx(AudioClip clip, float volume = 1f)
    {
        if (clip != null) sfx.PlayOneShot(clip, volume);
    }

    AudioSource NewSource(bool loop)
    {
        var source = gameObject.AddComponent<AudioSource>();
        source.loop = loop;
        source.playOnAwake = false;
        return source;
    }

    IEnumerator Crossfade(AudioClip clip)
    {
        var from = music[active];
        active = 1 - active;
        var to = music[active];
        to.clip = clip;
        to.volume = 0f;
        to.Play();

        float fromStart = from.volume;
        for (float t = 0f; t < crossfadeDuration; t += Time.unscaledDeltaTime)
        {
            float k = t / crossfadeDuration;
            from.volume = Mathf.Lerp(fromStart, 0f, k);
            to.volume = Mathf.Lerp(0f, musicVolume, k);
            yield return null;
        }
        from.Stop();
        to.volume = musicVolume;
    }
}
