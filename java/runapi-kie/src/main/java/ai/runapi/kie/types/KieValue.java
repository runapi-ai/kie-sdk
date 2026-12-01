package ai.runapi.kie.types;

import ai.runapi.core.types.RunApiValue;

abstract class KieValue extends RunApiValue {
  KieValue(String value) {
    super(value);
  }
}
