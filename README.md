<p align="center">
  <a href="https://runapi.ai"><img src="https://runapi.ai/icon.svg" height="56" alt="RunAPI"></a>
</p>

<h3 align="center">
  <a href="https://github.com/runapi-ai/kie-sdk">KIE API SDK for RunAPI</a>
</h3>

<p align="center">
  KIE API SDKs for JavaScript, Python, Ruby, Go, Java, and PHP on RunAPI.
</p>

<div align="center">

[![npm](https://img.shields.io/npm/v/@runapi.ai/kie)](https://www.npmjs.com/package/@runapi.ai/kie)
[![PyPI](https://img.shields.io/pypi/v/runapi-kie)](https://pypi.org/project/runapi-kie/)
[![RubyGems](https://img.shields.io/gem/v/runapi-kie)](https://rubygems.org/gems/runapi-kie)
[![Go Reference](https://pkg.go.dev/badge/github.com/runapi-ai/kie-sdk/go.svg)](https://pkg.go.dev/github.com/runapi-ai/kie-sdk/go)
[![Maven Central](https://img.shields.io/maven-central/v/ai.runapi/runapi-kie)](https://central.sonatype.com/artifact/ai.runapi/runapi-kie)
[![License](https://img.shields.io/github/license/runapi-ai/kie-sdk)](https://github.com/runapi-ai/kie-sdk/blob/main/LICENSE)

</div>
<br/>

The KIE API SDK packages JavaScript, Python, Ruby, Go, Java, and PHP clients for KIE on RunAPI. Use it for image and video upscaling workflows when your app needs typed request builders, predictable task polling, file upload helpers, account helpers, and consistent RunAPI errors.

KIE is listed in the RunAPI model catalog at https://runapi.ai/models/kie. Variant pages below carry pricing, rate-limit, and commercial-usage details. The public `kie-sdk` repository groups the non-PHP language packages, examples, CI, and release tags for this model. The PHP package is released from a split Composer repository.

## Install

```bash
npm install @runapi.ai/kie
pip install runapi-kie
gem install runapi-kie
go get github.com/runapi-ai/kie-sdk/go@latest
```

Gradle:

```kotlin
dependencies {
  implementation("ai.runapi:runapi-kie:0.1.0")
}
```

Maven:

```xml
<dependency>
  <groupId>ai.runapi</groupId>
  <artifactId>runapi-kie</artifactId>
  <version>0.1.0</version>
</dependency>
```

Use the Java BOM when installing multiple RunAPI Java modules:

```kotlin
dependencies {
  implementation(platform("ai.runapi:runapi-bom:0.12.0"))
  implementation("ai.runapi:runapi-kie")
}
```

The PHP package is published from the split Composer repository as `runapi-ai/kie`; see https://github.com/runapi-ai/kie-php for PHP install and examples.

## What you can build

- Build apps, agent workflows, batch jobs, and production services around KIE requests.
- Install only the language package your app needs while keeping one model-specific repository for docs and releases.
- Use `create` for submit-only jobs, `get` for status lookup, and `run` for submit-and-poll scripts.
- Upload local files, URL files, or base64 files through shared RunAPI file helpers.
- Handle validation, authentication, rate limits, insufficient credits, task failures, and polling timeouts through RunAPI SDK errors.

## Java quick start

```java
import ai.runapi.kie.KieClient;
import ai.runapi.kie.types.UpscaleImageParams;
import ai.runapi.kie.types.CompletedUpscaleImageResponse;
import ai.runapi.kie.types.UpscaleImageModel;

KieClient client = KieClient.builder()
    .apiKey(System.getenv("RUNAPI_API_KEY"))
    .build();

CompletedUpscaleImageResponse result = client.upscaleImage().run(
    UpscaleImageParams.builder()
        .model(UpscaleImageModel.KIE_UPSCALE_IMAGE)
        .sourceImageUrl("https://cdn.runapi.ai/public/samples/image.jpg")
        .upscaleFactor("2")
        .build()
);
```

Java packages target Java 8 bytecode and are tested on Java 8, 11, 17, and 21. Each model artifact depends on `ai.runapi:runapi-core`, so application code normally installs only `ai.runapi:runapi-kie`.

## Task lifecycle

Most media endpoints are asynchronous. `create()` submits a task and returns its id, `get(id)` fetches the latest task state, and `run(params)` creates the task and polls until it reaches a terminal state. In web request handlers, prefer `create()` plus webhook or later `get()` polling so the server does not hold a worker open.

## Repository layout

- `js/` publishes `@runapi.ai/kie`.
- `python/` publishes `runapi-kie`.
- `ruby/` publishes `runapi-kie`.
- `go/` publishes `github.com/runapi-ai/kie-sdk/go`.
- `java/` publishes `ai.runapi:runapi-kie` and uses `ai.runapi:runapi-core`.

## Public links

- Model page: https://runapi.ai/models/kie
- SDK docs: https://runapi.ai/docs/resources/sdks
- Product docs: https://runapi.ai/docs/api/kie/upscale-image
- SDK repository: https://github.com/runapi-ai/kie-sdk
- PHP package repository: https://github.com/runapi-ai/kie-php
- Skill repository: https://github.com/runapi-ai/kie
- Provider comparison: https://runapi.ai/providers/kie
- Full catalog: https://runapi.ai/models

## Pricing and variants

Use the most specific KIE variant page for pricing, rate limits, and commercial usage:
- [Image upscale](https://runapi.ai/models/kie/upscale-image)
- [Video upscale](https://runapi.ai/models/kie/upscale-video)

Default pricing link for the KIE SDK: https://runapi.ai/models/kie/upscale-image

## File storage

RunAPI-generated file URLs are temporary. Download and store generated images, videos, audio, or other files in your own durable storage within 7 days; do not treat returned URLs as long-term assets.

## FAQ

### Which package should I install for KIE work?

Install the model package for your language: `@runapi.ai/kie` on npm, `runapi-kie` on PyPI, `runapi-kie` on RubyGems, `github.com/runapi-ai/kie-sdk/go`, `ai.runapi:runapi-kie` on Maven Central, or `runapi-ai/kie` on Packagist. Install core SDK packages only when you are building shared SDK infrastructure.

### Where should public links point?

Primary KIE links point to https://runapi.ai/models/kie. Pricing and usage-policy links point to variant pages such as https://runapi.ai/models/kie/upscale-image. Provider comparisons point to https://runapi.ai/providers/kie, and broad browsing points to https://runapi.ai/models.

## License

Licensed under the Apache License, Version 2.0.
