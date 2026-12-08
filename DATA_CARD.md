# Data card

The current workspace has historical research scripts, notebooks and evaluation summaries. Dataset access and provenance require separate verification. The API tests use procedurally generated RGB images. The fixtures exercise software behavior and provide no evidence about model performance.

For evaluation, document the source, version, consent or access basis, labeling procedure, patient identifiers used for grouping, and train/validation/test manifests. Check exact duplicate hashes and patient identifier overlap across splits. Record unresolved near duplicates and how they were reviewed. Preserve manifest and checkpoint digests alongside metrics while keeping identifiers and images in approved storage.

Keep patient images, databases, dataset exports and checkpoint files outside Git and public build artifacts. Historical notebooks and generated overlays may embed image data and require review before redistribution.
