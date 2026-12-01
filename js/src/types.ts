import type { AsyncTaskStatus, TaskResponse } from '@runapi.ai/core';

/** Image upscaling model slug. */
export type KieUpscaleImageModel = 'kie-upscale-image';
/** Video upscaling model slug. */
export type KieUpscaleVideoModel = 'kie-upscale-video';
/** Image resolution multiplier. The service defaults to "2". */
export type UpscaleImageFactor = '1' | '2' | '4' | '8';
/** Target video resolution. The service defaults to 2K. */
export type UpscaleVideoResolution = '1080P' | '2K' | '4K';

export interface UpscaleImageParams {
  model: KieUpscaleImageModel;
  source_image_url: string;
  upscale_factor?: UpscaleImageFactor;
  callback_url?: string;
}

export interface UpscaleVideoParams {
  model: KieUpscaleVideoModel;
  source_video_url: string;
  resolution?: UpscaleVideoResolution;
  callback_url?: string;
}

/** Acknowledgement returned by `create()` before the task starts processing. */
export interface TaskCreateResponse {
  id: string;
  status: string;
}

/** URL to an upscaled image. */
export interface Image {
  url: string;
}

/** URL to an upscaled video. */
export interface Video {
  url: string;
}

/** Async image upscaling task result with lifecycle status. */
export interface UpscaleImageResponse extends TaskResponse {
  id: string;
  status: AsyncTaskStatus;
  /** Upscaled image files; populated once the task completes. */
  images?: Image[];
  error?: string;
  [key: string]: unknown;
}

/** Async video upscaling task result with lifecycle status. */
export interface UpscaleVideoResponse extends TaskResponse {
  id: string;
  status: AsyncTaskStatus;
  /** Upscaled video files; populated once the task completes. */
  videos?: Video[];
  error?: string;
  [key: string]: unknown;
}
