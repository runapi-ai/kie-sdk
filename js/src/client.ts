import { BaseClient, type ClientOptions } from '@runapi.ai/core';
import { UpscaleImage } from './resources/upscale-image';
import { UpscaleVideo } from './resources/upscale-video';

/**
 * Kie AI upscaling client for increasing image and video resolution.
 *
 * @example
 * ```typescript
 * import { KieClient } from '@runapi.ai/kie';
 * const client = new KieClient({ apiKey: 'sk-...' });
 * const result = await client.upscaleImage.run({
 *   model: 'kie-upscale-image',
 *   source_image_url: 'https://cdn.runapi.ai/public/samples/image.jpg',
 *   upscale_factor: '2',
 * });
 * console.log(result.images![0].url);
 * ```
 */
export class KieClient extends BaseClient {
  /** AI-powered image upscaling; supports 1x, 2x, 4x, and 8x factors. */
  public readonly upscaleImage: UpscaleImage;
  /** AI-powered video upscaling to 1080P, 2K, or 4K. */
  public readonly upscaleVideo: UpscaleVideo;

  constructor(options: ClientOptions = {}) {
    super(options);
    this.upscaleImage = new UpscaleImage(this.http);
    this.upscaleVideo = new UpscaleVideo(this.http);
  }
}
