// Dialogue content as an asset: Assets > Create > Game > Dialogue.
using UnityEngine;

[CreateAssetMenu(menuName = "Game/Dialogue")]
public class DialogueData : ScriptableObject
{
    [System.Serializable]
    public struct Line
    {
        public string speaker;
        [TextArea(2, 5)] public string text;
    }

    public Line[] lines;
}
