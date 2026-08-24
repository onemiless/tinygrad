from tinygrad.runtime.ops_amd import USB_AMD_IDS


def test_usb_amd_runtime_ids_are_explicit_and_exclude_persistent_personas():
  assert USB_AMD_IDS == ((0xADD1, 0x0001), (0x3801, 0x0001), (0xADD1, 0x0002))
  assert (0x174C, 0x2463) not in USB_AMD_IDS
  assert (0x174C, 0x2464) not in USB_AMD_IDS
  assert (0x2065, 0x2463) not in USB_AMD_IDS

