// Background layer that follows the camera by a fraction. 0 = fixed in the world, 1 = moves with the camera (sky).
// Endless X: set the SpriteRenderer Draw Mode to Tiled with width 3x the image, and enable Loop X.
// With Cinemachine: Project Settings > Script Execution Order, put ParallaxLayer after CinemachineBrain,
// or layers read last frame's camera position and jitter.
using UnityEngine;

public class ParallaxLayer : MonoBehaviour
{
    [SerializeField, Range(0f, 1f)] float parallax = 0.5f;
    [SerializeField] bool loopX = true;

    Transform cam;
    Vector3 lastCamPosition;
    float tileWidth;

    void Start()
    {
        if (Camera.main == null) { enabled = false; return; }
        cam = Camera.main.transform;
        lastCamPosition = cam.position;
        var sr = GetComponent<SpriteRenderer>();
        tileWidth = sr && sr.sprite ? sr.sprite.bounds.size.x * transform.lossyScale.x : 0f;
    }

    void LateUpdate()
    {
        Vector3 delta = cam.position - lastCamPosition;
        transform.position += new Vector3(delta.x * parallax, delta.y * parallax, 0f);
        lastCamPosition = cam.position;

        float offset = cam.position.x - transform.position.x;
        if (loopX && tileWidth > 0f && Mathf.Abs(offset) >= tileWidth)
            transform.position += Vector3.right * (Mathf.Sign(offset) * tileWidth);
    }
}
