// Typewriter dialogue box (TextMesh Pro, Input System). Unity 6: TMP ships inside the UI package.
// Setup: a Panel with two TMP texts (speaker, body); assign Advance Action (e.g. Player/Interact).
// Call: dialogueManager.Open(dialogueAsset);
using System.Collections;
using TMPro;
using UnityEngine;
using UnityEngine.InputSystem;

public class DialogueManager : MonoBehaviour
{
    [SerializeField] GameObject panel;
    [SerializeField] TMP_Text speakerText;
    [SerializeField] TMP_Text bodyText;
    [SerializeField] InputActionReference advanceAction;
    [SerializeField] float charsPerSecond = 40f;

    public bool IsOpen => panel.activeSelf;

    DialogueData current;
    int index;
    int openedFrame;
    Coroutine typing;

    void Awake()
    {
        if (panel == null || advanceAction == null)
        {
            Debug.LogError("Assign Panel and Advance Action on DialogueManager.", this);
            enabled = false; // OnEnable won't run either
            return;
        }
        panel.SetActive(false);
    }

    void OnEnable() => advanceAction.action.Enable();

    void Update()
    {
        // skip the frame we opened on, so the same key press doesn't also skip the first line
        if (IsOpen && Time.frameCount != openedFrame && advanceAction.action.WasPressedThisFrame()) Advance();
    }

    public void Open(DialogueData dialogue)
    {
        if (!enabled || dialogue == null || dialogue.lines.Length == 0) return;
        if (IsOpen) return; // the NPC's Interact press can also be the advance press: don't restart
        current = dialogue;
        index = 0;
        openedFrame = Time.frameCount;
        panel.SetActive(true);
        ShowLine();
    }

    void Advance()
    {
        if (typing != null) { FinishTyping(); return; } // first press completes the line
        if (++index < current.lines.Length) ShowLine();
        else panel.SetActive(false);
    }

    void ShowLine()
    {
        speakerText.text = current.lines[index].speaker;
        bodyText.text = current.lines[index].text;
        if (typing != null) StopCoroutine(typing);
        typing = StartCoroutine(TypeLine());
    }

    IEnumerator TypeLine()
    {
        bodyText.maxVisibleCharacters = 0;
        bodyText.ForceMeshUpdate();
        int total = bodyText.textInfo.characterCount;
        for (float shown = 0f; shown < total; shown += charsPerSecond * Time.unscaledDeltaTime)
        {
            bodyText.maxVisibleCharacters = (int)shown;
            yield return null;
        }
        bodyText.maxVisibleCharacters = int.MaxValue;
        typing = null;
    }

    void FinishTyping()
    {
        StopCoroutine(typing);
        typing = null;
        bodyText.maxVisibleCharacters = int.MaxValue;
    }
}
