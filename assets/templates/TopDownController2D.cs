// Unity 6.0+ top-down movement (Input System, linearVelocity).
// Setup: Rigidbody2D (Gravity Scale 0, Interpolate, Freeze Rotation Z) + Collider2D. Uses project-wide action "Move".
using UnityEngine;
using UnityEngine.InputSystem;

[RequireComponent(typeof(Rigidbody2D))]
public class TopDownController2D : MonoBehaviour
{
    [SerializeField] float moveSpeed = 5f;

    Rigidbody2D rb;
    InputAction move;
    Vector2 input;

    void Awake()
    {
        rb = GetComponent<Rigidbody2D>();
        if (InputSystem.actions == null)
        {
            Debug.LogError("No project-wide input actions: Project Settings > Input System Package.", this);
            enabled = false;
            return;
        }
        move = InputSystem.actions.FindAction("Move", true);
    }

    void Update() => input = move.ReadValue<Vector2>(); // keyboard composite is already normalized

    void FixedUpdate() => rb.linearVelocity = input * moveSpeed;
}
