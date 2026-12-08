# OralNet-B4 model card

OralNet-B4 is the active classifier architecture in OralVision AI. The research endpoint uses an EfficientNet-B4 backbone with a three-layer classification head and two output classes. Inference averages the suspicious-class softmax score from six views at 300 and 380 pixels. The reported spread is the standard deviation across those views. It has no established interpretation as clinical uncertainty.

## Evaluation status

The inherited registry records an internal ROC-AUC of 0.826, sensitivity of 0.705 and specificity of 0.802 on 400 specialist-labelled images at threshold 0.30. The registry flags possible overlap with training data. Checkpoints, the evaluation split and raw predictions were unavailable for independent reproduction. Report these figures only as historical internal observations.

## Intended use and limits

Use under a research protocol with approved inputs. The model score is experimental and has no established calibration as an individual cancer probability. Grad-CAM and LIME show model behavior. GrabCut outlines are weak localization estimates. A low score does not rule out cancer. See [medical disclaimer](MEDICAL_DISCLAIMER.md) and [data card](DATA_CARD.md).

The MobileNetV2 classifier remains a historical experiment. The active service does not serve it.
