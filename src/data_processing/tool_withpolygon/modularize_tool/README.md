# Local research annotation tooling

These legacy desktop and Streamlit interfaces are not part of the public frontend or the supported FastAPI service. They are retained for controlled research and maintenance. Do not expose them to a network, upload real patient images, or interpret any output as diagnosis or clinical guidance.

## Checkpoint policy

The tool accepts a local tensor-state checkpoint only after its bytes match an independently approved SHA-256. Set `ORALVISION_ANNOTATION_SHA256` to the value obtained separately from the authorized custodian; do not approve a file by hashing the unverified file you want to open. No checkpoint is shipped in the repository or Docker build. The preserved parameter shape must match the original architecture strictly; failure disables analysis. Do not retry with unrestricted loading or replace missing weights with a different model.

Streamlit does not offer image input when the checkpoint cannot be approved. The desktop app leaves loading and analysis disabled in the same condition. The CPU dependency pair aligns with the maintained API's Torch and Torchvision versions, but this is a separate dependency environment and does not change the API requirements.

## Verify the boundary without a model

From this directory, `python -m unittest test_checkpoint.py` uses synthetic bytes and a fake loader. It verifies that a missing or mismatched digest prevents loading, and that the successful path passes the verified bytes to a tensor-only loader. It neither downloads weights nor validates model performance. The Docker build context intentionally excludes datasets, weights, output images and local settings.

For the maintained app, see the [root project](../../../../README.md), its [privacy policy](../../../../PRIVACY.md), and the [research-only disclaimer](../../../../MEDICAL_DISCLAIMER.md).
