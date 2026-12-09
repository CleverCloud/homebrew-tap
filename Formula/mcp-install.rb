class McpInstall < Formula
  desc "Install one MCP server into every agent harness CLI found on the machine"
  homepage "https://github.com/CleverCloud/mcp-install"
  url "https://crates.io/api/v1/crates/mcp-install/0.5.0/download"
  version "0.5.0"
  sha256 "3638a6e6b4054379d58689fc863cff6ecafb59836b2ad8e9f2cc31381c78d87d"
  license "Apache-2.0"

  depends_on "rust" => :build

  def install
    system "cargo", "install", "--locked", "--root", prefix, "--path", "."
  end

  test do
    system bin/"mcp-install", "--help"
  end
end
