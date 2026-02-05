import sys
import os
from datetime import datetime

def generate_report(role_context, news_items, conclusions, output_path):
    """
    Generates a .txt report based on the provided data.
    Strictly follows the user's requirement: no markdown symbols (*, -, _, [, ]).
    """
    current_date = datetime.now().strftime("%d.%m.%Y")
    
    report_content = f"ДАТА ЗАПРОСА: {current_date}\n\n"
    
    report_content += "КОНТЕКСТ РОЛИ\n\n"
    report_content += role_context.strip() + "\n\n"
    
    report_content += "НОВОСТИ\n\n"
    for i, item in enumerate(news_items, 1):
        # item is expected to be a dict with 'summary', 'url', and 'date'
        summary = item.get('summary', '').replace('*', '').replace('-', '').replace('_', '').replace('[', '').replace(']', '')
        url = item.get('url', '')
        date = item.get('date', '')
        report_content += f"{i}. {summary} {url} (дата: {date})\n\n"
    
    report_content += "ВЫВОДЫ\n\n"
    report_content += conclusions.strip().replace('*', '').replace('-', '').replace('_', '').replace('[', '').replace(']', '') + "\n"
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(report_content)
    
    return output_path

if __name__ == "__main__":
    # Simple CLI for testing or direct use
    if len(sys.argv) < 2:
        print("Usage: python generate_report.py <output_path>")
        sys.exit(1)
    
    # This is a placeholder for actual logic if called as a script
    # In practice, the agent will use the logic within its context.
    pass
