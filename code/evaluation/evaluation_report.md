# Evaluation Report

## Model Used

Gemini 2.5 Flash

## Approximate Model Calls

### Sample Evaluation

* One Gemini API call per image processed.
* Total sample calls approximately equal to the number of sample images.

### Test Processing

* One Gemini API call per image.
* Multi-image claims generate one call for each submitted image.

## Approximate Token Usage

Per request:

* Input: claim text, evidence requirements, instructions, and image.
* Estimated input tokens: 300–800.
* Estimated output tokens: 100–250.

## Images Processed

* Images are processed individually.
* Multiple images belonging to the same claim are evaluated separately.
* The system selects the best available evidence from the processed image set.

## Cost Estimate

Development used Gemini 2.5 Flash free-tier access.

Assumptions:

* One model call per image.
* Approximately 400–1000 total tokens per request.
* Cost scales linearly with image count.

The expected processing cost for the provided dataset is low because no repeated image analysis or unnecessary duplicate calls are performed.

## Runtime Estimate

* Approximately 2–5 seconds per image depending on API latency.
* Runtime increases linearly with image count.
* Claims are currently processed sequentially.

## TPM / RPM Considerations

* Requests are processed one image at a time.
* No aggressive parallelization is used.
* Sequential processing reduces risk of rate-limit violations.
* Retry logic is recommended for temporary API failures.

## Optimization Strategy

* One model call per image.
* Structured output parsing reduces post-processing overhead.
* Evidence requirements are injected into the prompt.
* User history is incorporated as risk context.
* Duplicate image analysis is avoided.

## Limitations

* Decision quality depends on image quality and visibility.
* Some claims may require manual review when evidence is insufficient.
* User history contributes risk context but does not override visual evidence.
