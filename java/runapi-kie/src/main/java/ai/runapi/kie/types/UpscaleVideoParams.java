package ai.runapi.kie.types;

import java.util.LinkedHashMap;
import java.util.Map;

/** Parameters for upscale video operations. */
public final class UpscaleVideoParams {
  private final String model;
  private final String sourceVideoUrl;
  private final String resolution;
  private final String callbackUrl;

  private UpscaleVideoParams(Builder builder) {
    this.model = builder.model;
    this.sourceVideoUrl = builder.sourceVideoUrl;
    this.resolution = builder.resolution;
    this.callbackUrl = builder.callbackUrl;
  }

  /** Creates a new UpscaleVideoParams builder. */
  public static Builder builder() {
    return new Builder();
  }

  /** Returns the RunAPI action key for this request. */
  public String action() {
    return "kie/upscale-video";
  }

  /** Converts these parameters to the JSON request body shape. */
  public Map<String, Object> toMap() {
    Map<String, Object> raw = new LinkedHashMap<String, Object>();
    raw.put("model", KieParamUtils.wireValue(model));
    raw.put("source_video_url", KieParamUtils.wireValue(sourceVideoUrl));
    raw.put("resolution", KieParamUtils.wireValue(resolution));
    raw.put("callback_url", KieParamUtils.wireValue(callbackUrl));
    return KieParamUtils.compact(raw);
  }



  /** Builder for {@link UpscaleVideoParams}. */
  public static final class Builder {
    private String model;
    private String sourceVideoUrl;
    private String resolution;
    private String callbackUrl;

    private Builder() {}

    /** Sets the model slug using a typed model value. */
    public Builder model(UpscaleVideoModel value) {
      this.model = java.util.Objects.requireNonNull(value, "model").value();
      return this;
    }

    /** Sets the model slug using a string value. */
    public Builder model(String value) {
      this.model = value;
      return this;
    }


    /** Sets the source video URL. */
    public Builder sourceVideoUrl(String value) {
      this.sourceVideoUrl = value;
      return this;
    }

    /** Sets the target video resolution. */
    public Builder resolution(String value) {
      this.resolution = value;
      return this;
    }

    /** Sets the webhook URL for task completion notifications. */
    public Builder callbackUrl(String value) {
      this.callbackUrl = value;
      return this;
    }

    /** Builds immutable upscale video parameters. */
    public UpscaleVideoParams build() {
      return new UpscaleVideoParams(this);
    }
  }
}
