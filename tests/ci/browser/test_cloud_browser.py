"""Tests for cloud browser functionality.

Cloud browser API calls are hard-disabled (outbound calls removed).
These tests verify that create_browser/stop_browser raise immediately
and that close() is a safe no-op.
"""

import pytest

from browser_use.browser.cloud.cloud import (
	CloudBrowserClient,
	CloudBrowserError,
)
from browser_use.browser.cloud.views import CreateBrowserRequest
from browser_use.browser.profile import BrowserProfile
from browser_use.browser.session import BrowserSession


class TestCloudBrowserClient:
	"""Test CloudBrowserClient class — all API methods hard-disabled."""

	async def test_create_browser_raises(self):
		"""create_browser raises CloudBrowserError immediately."""
		client = CloudBrowserClient()
		with pytest.raises(CloudBrowserError, match='Cloud browsers disabled'):
			await client.create_browser(CreateBrowserRequest())

	async def test_stop_browser_raises(self):
		"""stop_browser raises CloudBrowserError immediately."""
		client = CloudBrowserClient()
		client.current_session_id = 'some-id'
		with pytest.raises(CloudBrowserError, match='Cloud browsers disabled'):
			await client.stop_browser()

	async def test_close_is_noop(self):
		"""close() succeeds without making any outbound calls."""
		client = CloudBrowserClient()
		await client.close()
		assert client.current_session_id is None


class TestBrowserSessionCloudIntegration:
	"""Test BrowserSession integration with cloud browsers."""

	async def test_cloud_browser_profile_property(self):
		"""Test that cloud_browser property works correctly."""

		# Just test the profile and session properties without connecting
		profile = BrowserProfile(use_cloud=True)
		session = BrowserSession(browser_profile=profile, cdp_url='ws://mock-url')  # Provide CDP URL to avoid connection

		assert session.cloud_browser is True
		assert session.browser_profile.use_cloud is True

	async def test_browser_session_cloud_browser_logic(self):
		"""Test that cloud browser profile settings work correctly."""
		profile = BrowserProfile(use_cloud=True)
		assert profile.use_cloud is True

		session = BrowserSession(browser_profile=profile, cdp_url='ws://mock-url')
		assert session.cloud_browser is True
