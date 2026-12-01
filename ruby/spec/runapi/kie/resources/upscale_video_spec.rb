# frozen_string_literal: true

require "spec_helper"

RSpec.describe RunApi::Kie::Resources::UpscaleVideo do
  let(:http) { instance_double(RunApi::Core::HttpClient) }
  let(:resource) { described_class.new(http) }
  let(:endpoint) { "/api/v1/kie/upscale_video" }

  it "POSTs video upscale requests" do
    params = {
      model: "kie-upscale-video",
      source_video_url: "https://cdn.runapi.ai/public/samples/video-lowres.mp4",
      resolution: "2K"
    }
    expect(http).to receive(:request).with(:post, endpoint, body: params).and_return("id" => "vid-1")

    result = resource.create(**params)
    expect(result).to be_a(RunApi::Kie::Types::UpscaleVideoResponse)
    expect(result.id).to eq("vid-1")
  end

  it "allows omitting resolution" do
    params = {
      model: "kie-upscale-video",
      source_video_url: "https://cdn.runapi.ai/public/samples/video-lowres.mp4"
    }
    expect(http).to receive(:request).with(:post, endpoint, body: params).and_return("id" => "vid-2")

    result = resource.create(**params)
    expect(result.id).to eq("vid-2")
  end

  it "GETs video upscale results" do
    expect(http).to receive(:request).with(:get, "#{endpoint}/vid-1")
      .and_return("id" => "vid-1", "status" => "completed", "videos" => [{"url" => "https://cdn-video.runapi.ai/kie/result.mp4"}])

    result = resource.get("vid-1")
    expect(result.videos.first.url).to eq("https://cdn-video.runapi.ai/kie/result.mp4")
  end
end
