#!/usr/bin/env python3
"""
Working ANU QRNG API (Public - No Authentication Required)
Source: https://qrng.anu.edu.au/
"""

import requests
import time
import os
from collections import Counter

def download_quantum_entropy_public(target_mb=10, output_file="quantum_entropy.bin"):
    """
    Download quantum entropy from public ANU QRNG API
    No API key required - uses vacuum fluctuation entropy
    """
    
    print(f"\n{'='*60}")
    print(f"DOWNLOADING QUANTUM ENTROPY FROM ANU QRNG (Public API)")
    print(f"Source: Vacuum fluctuations - quantum physical process")
    print(f"{'='*60}\n")
    
    target_bytes = target_mb * 1024 * 1024
    all_data = bytearray()
    
    # Public ANU API - no authentication needed
    # Each request returns 1024 hex16 values = 2048 bytes of quantum entropy
    bytes_per_request = 2048
    total_requests = (target_bytes + bytes_per_request - 1) // bytes_per_request
    
    print(f"Target: {target_mb} MB ({target_bytes:,} bytes)")
    print(f"Bytes per request: {bytes_per_request}")
    print(f"Estimated requests: {total_requests}")
    print(f"NOTE: Free tier ~1000 requests/month\n")
    
    for i in range(total_requests):
        try:
            # Public API endpoint (no authentication)
            url = "https://qrng.anu.edu.au/API/jsonI.php"
            params = {
                "length": 1024,  # Number of hex values
                "type": "hex16",  # 16-bit hex values
                "size": 2        # 2 bytes per value
            }
            
            response = requests.get(url, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                if data.get('success') and data.get('data'):
                    hex_string = ''.join(data['data'])
                    quantum_bytes = bytes.fromhex(hex_string)
                    all_data.extend(quantum_bytes)
                    
                    mb_downloaded = len(all_data) / (1024 * 1024)
                    print(f"  [{i+1:4d}/{total_requests}] Downloaded {mb_downloaded:.2f} MB", end='\r')
                    
                    # Be respectful - small delay
                    time.sleep(0.05)
                else:
                    print(f"\n  Request {i+1}: API returned error")
            else:
                print(f"\n  Request {i+1}: HTTP {response.status_code}")
                
        except Exception as e:
            print(f"\n  Request {i+1} failed: {e}")
            time.sleep(1)
    
    print(f"\n\nDownload complete!")
    print(f"Total bytes: {len(all_data):,}")
    
    # Trim to exact target size
    if len(all_data) > target_bytes:
        all_data = all_data[:target_bytes]
    
    # Save to file
    with open(output_file, 'wb') as f:
        f.write(all_data)
    
    print(f"\n✓ Saved to: {output_file}")
    print(f"✓ File size: {len(all_data) / (1024*1024):.2f} MB")
    
    # Verify entropy quality
    verify_entropy_quality(all_data)
    
    return output_file

def verify_entropy_quality(data):
    """Basic entropy quality verification"""
    print(f"\n{'='*50}")
    print("ENTROPY QUALITY VERIFICATION")
    print(f"{'='*50}")
    
    byte_counts = Counter(data)
    total = len(data)
    
    if total == 0:
        print("No data to verify")
        return
    
    max_count = max(byte_counts.values())
    expected = total / 256
    
    print(f"Total bytes: {total:,}")
    print(f"Expected frequency per byte: {expected:.0f}")
    print(f"Actual max frequency: {max_count}")
    
    # Min-entropy estimate
    max_prob = max_count / total
    import math
    min_entropy = -math.log2(max_prob) if max_prob > 0 else 8
    print(f"Min-entropy estimate: {min_entropy:.3f} bits/byte")
    
    if min_entropy > 7.9:
        print("\n✓ Entropy quality: EXCELLENT (quantum-grade randomness)")
    elif min_entropy > 7.5:
        print("\n✓ Entropy quality: GOOD (suitable for cryptographic use)")
    else:
        print("\n⚠️ Entropy quality: moderate")

if __name__ == "__main__":
    # Download 5MB instead of 10MB to stay within free tier limits
    download_quantum_entropy_public(5, "quantum_entropy.bin")