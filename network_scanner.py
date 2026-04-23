import random
import time

def get_network_status():
    """Simulates checking network devices for configuration compliance and uptime."""
    devices = [
        {"hostname": "rt-dubai-01", "ip": "10.0.1.1", "status": "Online", "latency": random.randint(5, 20)},
        {"hostname": "sw-dubai-core", "ip": "10.0.1.2", "status": "Online", "latency": random.randint(1, 5)},
        {"hostname": "fw-edge-01", "ip": "10.0.2.1", "status": "Online", "latency": random.randint(10, 30)},
        {"hostname": "rt-london-01", "ip": "10.1.1.1", "status": "Online", "latency": random.randint(80, 120)}
    ]
    return devices

def get_cloud_health():
    """Simulates API calls to AWS/Azure for service health."""
    services = {
        "AWS EC2": "Operational",
        "AWS S3": "Operational",
        "Azure VMs": "Operational",
        "Azure VNet": "Degraded Performance" if random.random() > 0.9 else "Operational"
    }
    return services
