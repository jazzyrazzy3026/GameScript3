from gs3.modules import create_service_registry
def test_all_services_registered():
 r=create_service_registry();assert len(r)==19;assert 'NetworkingService' in r and 'ServerService' in r