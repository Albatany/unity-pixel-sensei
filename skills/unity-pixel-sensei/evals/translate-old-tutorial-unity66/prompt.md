---
tags: [unity-pixel-sensei]
max_turns: 10
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

I'm on Unity 6.6. This is from a 2021 YouTube tutorial and it's full of errors, fix it:

```csharp
using UnityEngine;
using Cinemachine;

public class GameManager : MonoBehaviour
{
    public static GameManager Instance;
    public CinemachineVirtualCamera vcam;
    Rigidbody2D rb;

    void Awake() { Instance = this; rb = FindObjectOfType<PlayerTag>().GetComponent<Rigidbody2D>(); }

    void Update()
    {
        if (Input.GetKeyDown(KeyCode.R)) rb.velocity = Vector2.zero;
    }
}
```
