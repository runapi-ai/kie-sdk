# frozen_string_literal: true

require "spec_helper"

RSpec.describe RunApi::Kie::Resources::UpscaleImage do
  let(:http) { instance_double(RunApi::Core::HttpClient) }
  let(:resource) { described_class.new(http) }
  let(:endpoint) { "/api/v1/kie/upscale_image" }

  it "POSTs image upscale requests" do
    params = {
      model: "kie-upscale-image",
      source_image_url: "https://cdn.runapi.ai/public/samples/upscale.jpg",
      upscale_factor: "4"
    }
    expect(http).to receive(:request).with(:post, endpoint, body: params).and_return("id" => "img-1")

    result = resource.create(**params)
    expect(result).to be_a(RunApi::Kie::Types::UpscaleImageResponse)
    expect(result.id).to eq("img-1")
  end

  it "GETs completed image upscale results" do
    expect(http).to receive(:request).with(:get, "#{endpoint}/img-1")
      .and_return("id" => "img-1", "status" => "completed", "images" => [{"url" => "https://file.runapi.ai/image.png"}])

    result = resource.get("img-1")
    expect(result.images.first.url).to eq("https://file.runapi.ai/image.png")
  end
end
