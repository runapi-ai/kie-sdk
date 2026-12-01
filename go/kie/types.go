package kie

import "github.com/runapi-ai/core-sdk/go/core"

// TaskStatus is the async task lifecycle state (e.g. "processing", "completed", "failed").
type TaskStatus string

// UpscaleImageParams configures image upscaling.
// UpscaleFactor defaults to "2" and accepts "1", "2", "4", or "8".
type UpscaleImageParams struct {
	Model          string `json:"model" help:"required; model slug"`
	SourceImageURL string `json:"source_image_url" help:"required; public input image URL"`
	UpscaleFactor  string `json:"upscale_factor,omitempty" help:"optional; image resolution multiplier"`
	CallbackURL    string `json:"callback_url,omitempty" help:"optional; webhook URL"`
}

// UpscaleVideoParams configures video upscaling.
// Resolution defaults to 2K and accepts 1080P, 2K, or 4K.
type UpscaleVideoParams struct {
	Model          string `json:"model" help:"required; model slug"`
	SourceVideoURL string `json:"source_video_url" help:"required; public input video URL"`
	Resolution     string `json:"resolution,omitempty" help:"optional; target video resolution"`
	CallbackURL    string `json:"callback_url,omitempty" help:"optional; webhook URL"`
}

// AsyncTaskResponse carries the task ID, lifecycle status, and error for all Kie async operations.
type AsyncTaskResponse struct {
	Usage  *core.TaskUsage `json:"usage,omitempty"`
	ID     string          `json:"id"`
	Status TaskStatus      `json:"status"`
	Error  string          `json:"error,omitempty"`
}

func (r AsyncTaskResponse) GetID() string     { return r.ID }
func (r AsyncTaskResponse) GetStatus() string { return string(r.Status) }
func (r AsyncTaskResponse) GetError() string  { return r.Error }

// Image holds a URL to an upscaled image.
type Image struct {
	URL string `json:"url"`
}

// Video holds a URL to an upscaled video.
type Video struct {
	URL string `json:"url"`
}

// UpscaleImageResponse is the result of an image upscaling task.
type UpscaleImageResponse struct {
	AsyncTaskResponse
	Images []Image `json:"images,omitempty"`
}

// UpscaleVideoResponse is the result of a video upscaling task.
type UpscaleVideoResponse struct {
	AsyncTaskResponse
	Videos []Video `json:"videos,omitempty"`
}
