
import argparse
from app.agent.loop import Agent

parser = argparse.ArgumentParser(description='Agentic Rental Booking – CLI (GPT‑4.1 Planner, Email)')
parser.add_argument('--city', required=True)
parser.add_argument('--start', dest='start_date', required=True)
parser.add_argument('--end', dest='end_date', required=True)
parser.add_argument('--guests', type=int, default=1)
parser.add_argument('--budget', dest='max_price_per_night', type=float, required=True)
parser.add_argument('--bedrooms', type=int, default=1)
parser.add_argument('--email', dest='user_email', required=True)
args = parser.parse_args()

goal = dict(
    city=args.city,
    user_email=args.user_email,
    start_date=args.start_date,
    end_date=args.end_date,
    guests=args.guests,
    max_price_per_night=args.max_price_per_night,
    bedrooms=args.bedrooms,
)

agent = Agent(goal)
result = agent.run()

print('=== RUN RESULT ===')
for log in result['logs']:
    print(f"Step {log['step']}")
    print('Observation:', log['observation'])
    print('Decision:', log['decision'])
    print('Result:', log['result'])

print('Final State:', result['final_state'])
