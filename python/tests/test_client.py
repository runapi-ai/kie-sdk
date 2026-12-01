import pytest

from runapi.core import config
from runapi.core.errors import AuthenticationError
from runapi.kie import KieClient
from runapi.kie.resources.upscale_image import UpscaleImage
from runapi.kie.resources.upscale_video import UpscaleVideo
from runapi.kie.types import (
    CompletedUpscaleImageResponse,
    CompletedUpscaleVideoResponse,
    UpscaleImageResponse,
    UpscaleVideoResponse,
)


class FakeHttp:
    def __init__(self, *responses):
        self._responses = list(responses)
        self.calls = []

    def request(self, method, path, body=None, options=None):
        self.calls.append((method, path, body))
        if self._responses:
            return self._responses.pop(0)
        return {"id": "task_1", "status": "pending"}


@pytest.fixture(autouse=True)
def reset_config(monkeypatch):
    monkeypatch.delenv("RUNAPI_API_KEY", raising=False)
    monkeypatch.setattr(config, "api_key", None)
    yield


# --- auth -----------------------------------------------------------------


def test_accepts_api_key_parameter():
    assert isinstance(KieClient(api_key="k", http_client=FakeHttp()), KieClient)


def test_falls_back_to_global(monkeypatch):
    monkeypatch.setattr(config, "api_key", "global-key")
    assert isinstance(KieClient(http_client=FakeHttp()), KieClient)


def test_falls_back_to_env(monkeypatch):
    monkeypatch.setenv("RUNAPI_API_KEY", "env-key")
    assert isinstance(KieClient(http_client=FakeHttp()), KieClient)


def test_raises_without_api_key():
    with pytest.raises(AuthenticationError, match="API key is required"):
        KieClient()


# --- injection / accessors ------------------------------------------------


def test_uses_injected_http_client():
    fake = FakeHttp()
    client = KieClient(api_key="k", http_client=fake)
    assert client.upscale_image._http is fake
    assert client.upscale_video._http is fake


def test_exposes_resource_accessors():
    client = KieClient(api_key="k", http_client=FakeHttp())
    assert isinstance(client.upscale_image, UpscaleImage)
    assert isinstance(client.upscale_video, UpscaleVideo)


# --- request shapes -------------------------------------------------------


def test_create_posts_compacted_body():
    fake = FakeHttp({"id": "t1", "status": "pending"})
    client = KieClient(api_key="k", http_client=fake)
    result = client.upscale_image.create(
        model="kie-upscale-image",
        source_image_url="https://x/y.jpg",
        upscale_factor="4",
        note=None,
    )
    assert fake.calls == [
        (
            "post",
            "/api/v1/kie/upscale_image",
            {"model": "kie-upscale-image", "source_image_url": "https://x/y.jpg", "upscale_factor": "4"},
        )]
    assert isinstance(result, UpscaleImageResponse)


def test_get_fetches_by_id():
    fake = FakeHttp({"id": "t1", "status": "processing"})
    client = KieClient(api_key="k", http_client=fake)
    client.upscale_image.get("t1")
    assert fake.calls == [("get", "/api/v1/kie/upscale_image/t1", None)]


def test_video_create_posts_compacted_body():
    fake = FakeHttp({"id": "t1", "status": "pending"})
    client = KieClient(api_key="k", http_client=fake)
    result = client.upscale_video.create(
        model="kie-upscale-video",
        source_video_url="https://x/y.mp4",
        resolution="2K",
    )
    assert fake.calls == [
        (
            "post",
            "/api/v1/kie/upscale_video",
            {"model": "kie-upscale-video", "source_video_url": "https://x/y.mp4", "resolution": "2K"},
        )]
    assert isinstance(result, UpscaleVideoResponse)


def test_run_narrows_completed_image_type():
    fake = FakeHttp(
        {"id": "t1", "status": "pending"},
        {"id": "t1", "status": "completed", "usage": {"cost": 0.05}, "images": [{"url": "https://x/y.png"}]},
    )
    client = KieClient(api_key="k", http_client=fake)
    result = client.upscale_image.run(
        model="kie-upscale-image", source_image_url="https://x/y.jpg", upscale_factor="4"
    )
    assert isinstance(result, CompletedUpscaleImageResponse)
    assert result.images[0].url == "https://x/y.png"


def test_run_narrows_completed_video_type():
    fake = FakeHttp(
        {"id": "t1", "status": "pending"},
        {"id": "t1", "status": "completed", "usage": {"cost": 0.05}, "videos": [{"url": "https://x/y.mp4"}]},
    )
    client = KieClient(api_key="k", http_client=fake)
    result = client.upscale_video.run(
        model="kie-upscale-video", source_video_url="https://x/y.mp4", resolution="2K"
    )
    assert isinstance(result, CompletedUpscaleVideoResponse)
    assert result.videos[0].url == "https://x/y.mp4"


def test_video_allows_default_resolution():
    fake = FakeHttp({"id": "t1", "status": "pending"})
    client = KieClient(api_key="k", http_client=fake)
    client.upscale_video.create(
        model="kie-upscale-video", source_video_url="https://x/y.mp4"
    )
    _, _, body = fake.calls[0]
    assert "resolution" not in body
