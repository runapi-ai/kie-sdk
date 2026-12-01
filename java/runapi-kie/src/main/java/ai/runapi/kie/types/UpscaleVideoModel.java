package ai.runapi.kie.types;

import com.fasterxml.jackson.annotation.JsonCreator;

/** Model slug for upscale video operations. */
public final class UpscaleVideoModel extends KieValue {
  /** kie-upscale-video model slug. */
  public static final UpscaleVideoModel KIE_UPSCALE_VIDEO = new UpscaleVideoModel("kie-upscale-video");

  /** Creates a model value from a literal model slug. */
  @JsonCreator
  public UpscaleVideoModel(String value) {
    super(value);
  }
}
