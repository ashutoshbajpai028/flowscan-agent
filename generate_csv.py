import csv

def parse_and_generate_csv(input_file, output_file):
    with open(input_file, 'r') as f:
        content = f.read()

    sections = content.split('---')
    services_raw = sections[0].strip().split('\n')
    events_raw = sections[1].strip().split('\n')
    mappings_raw = sections[2].strip().split('\n')

    # Parse Events
    events = {}
    for line in events_raw:
        parts = line.split('\t')
        if len(parts) >= 4:
            ui_label = parts[0].strip()
            event_slug = parts[1].strip()
            success_comment = parts[2].strip()
            fail_comment = parts[3].strip()
            events[event_slug] = {
                'ui_label': ui_label,
                'success': success_comment,
                'fail': fail_comment
            }
            
    # Parse Services
    services = {}
    for line in services_raw[1:]: # skip header
        parts = line.split('\t')
        if len(parts) >= 3:
            service_name = parts[1].strip()
            service_slug = parts[2].strip()
            services[service_slug] = service_name
        elif len(parts) == 2:
            service_name = parts[0].strip()
            service_slug = parts[1].strip()
            services[service_slug] = service_name

    # Parse Mappings
    final_mappings = []
    for line in mappings_raw:
        parts = line.split('\t')
        if len(parts) == 2:
            service_slug = parts[0].strip()
            event_slug = parts[1].strip()
            
            if event_slug in events:
                event_data = events[event_slug]
                service_name = services.get(service_slug, service_slug)
                
                success = event_data['success'].replace('_service_name_', service_name).replace('__SERVICE_NAME__', service_name)
                fail = event_data['fail'].replace('_service_name_', service_name).replace('__SERVICE_NAME__', service_name)
                
                final_mappings.append([
                    event_data['ui_label'],
                    event_slug,
                    service_slug,
                    success,
                    fail
                ])
        elif len(parts) == 1 and parts[0].strip() == 'login':
            final_mappings.append([
                'Login',
                'login',
                'login',
                'Login Successful',
                'Login Failed'
            ])

    with open(output_file, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['UI Label', 'Event Name', 'Service Slug', 'Success Comment', 'Failure Comment'])
        writer.writerows(final_mappings)

if __name__ == '__main__':
    parse_and_generate_csv('raw_mapping.txt', 'real_events.csv')
