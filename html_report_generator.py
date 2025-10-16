import datetime

def generate_report(bugs, causes, template_path='templates/report_template.html', output_dir='reports/'):
    with open(template_path, 'r') as f:
        template = f.read()
    
    date = datetime.datetime.now().strftime('%Y%m%d')
    content = f"Bugs: {', '.join(bugs)}\nCauses: {', '.join(causes)}"
    report = template.replace('{{content}}', content).replace('{{date}}', date)
    
    output_file = f"{output_dir}bug_report_{date}.html"
    with open(output_file, 'w') as f:
        f.write(report)