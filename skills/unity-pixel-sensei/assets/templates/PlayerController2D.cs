// Unity 6.0+ platformer controller (Input System 1.8+ project-wide actions, linearVelocity). On 2022.3 with Input System 1.8+, rename linearVelocity to velocity; older setups need an InputActionReference instead of InputSystem.actions.
// Setup: Rigidbody2D (Interpolate, Freeze Rotation Z) + Collider2D; empty child "GroundCheck" at the feet;
// put ground tiles on a "Ground" layer and select it in Ground Layer. Uses the default project-wide
// actions "Move" and "Jump" (Project Settings > Input System Package).
using UnityEngine;
using UnityEngine.InputSystem;

[RequireComponent(typeof(Rigidbody2D))]
public class PlayerController2D : MonoBehaviour
{
    [SerializeField] float moveSpeed = 7f;
    [SerializeField] float jumpSpeed = 13f;
    [SerializeField] float coyoteTime = 0.1f;
    [SerializeField] float jumpBufferTime = 0.1f;
    [SerializeField] Transform groundCheck;
    [SerializeField] Vector2 groundCheckSize = new Vector2(0.5f, 0.1f);
    [SerializeField] LayerMask groundLayer;

    Rigidbody2D rb;
    InputAction move, jump;
    float coyoteTimer, bufferTimer;
    bool jumpReleased;

    void Awake()
    {
        rb = GetComponent<Rigidbody2D>();
        if (groundCheck == null)
        {
            Debug.LogError("Assign Ground Check (an empty child at the feet).", this);
            enabled = false;
            return;
        }
        if (InputSystem.actions == null)
        {
            Debug.LogError("No project-wide input actions: Project Settings > Input System Package.", this);
            enabled = false;
            return;
        }
        move = InputSystem.actions.FindAction("Move", true);
        jump = InputSystem.actions.FindAction("Jump", true);
    }

    void Update()
    {
        bool grounded = Physics2D.OverlapBox(groundCheck.position, groundCheckSize, 0f, groundLayer);
        coyoteTimer = grounded ? coyoteTime : coyoteTimer - Time.deltaTime;
        bufferTimer = jump.WasPressedThisFrame() ? jumpBufferTime : bufferTimer - Time.deltaTime;
        jumpReleased |= jump.WasReleasedThisFrame();
    }

    void FixedUpdate()
    {
        var velocity = new Vector2(move.ReadValue<Vector2>().x * moveSpeed, rb.linearVelocity.y);

        if (bufferTimer > 0f && coyoteTimer > 0f)
        {
            velocity.y = jumpSpeed;
            bufferTimer = coyoteTimer = 0f;
        }
        if (jumpReleased && velocity.y > 0f) velocity.y *= 0.5f; // releasing early = short hop
        jumpReleased = false;

        rb.linearVelocity = velocity;
    }

    void OnDrawGizmosSelected()
    {
        if (groundCheck) Gizmos.DrawWireCube(groundCheck.position, groundCheckSize);
    }
}
