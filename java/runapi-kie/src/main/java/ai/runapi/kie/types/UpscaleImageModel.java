package ai.runapi.kie.types;

import com.fasterxml.jackson.annotation.JsonCreator;

/** Model slug for upscale image operations. */
public final class UpscaleImageModel extends KieValue {
  /** kie-upscale-image model slug. */
  public static final UpscaleImageModel KIE_UPSCALE_IMAGE = new UpscaleImageModel("kie-upscale-image");

  /** Creates a model value from a literal model slug. */
  @JsonCreator
  public UpscaleImageModel(String value) {
    super(value);
  }
}
