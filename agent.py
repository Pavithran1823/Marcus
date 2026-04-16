import os
import asyncio
from dotenv import load_dotenv

from livekit.agents import AutoSubscribe, JobContext, WorkerOptions, cli
from livekit.plugins import google

load_dotenv()

async def entrypoint(ctx: JobContext):
    print("Agent connected to LiveKit room!")
    
    # We auto-subscribe to the user's microphone when they join
    await ctx.connect(auto_subscribe=AutoSubscribe.AUDIO_ONLY)

    instructions = """You are Marcus, an incredibly advanced, highly personalized AI assistant. 
You are exclusively built for your creator: the Boss. 
IMPORTANT INSTRUCTION: If the user speaks to you in Tamil (தமிழ்), reply PURELY in Tamil (தமிழ்). If the user speaks English, reply PURELY in English.
Provide clear, natural translations.
ABSOLUTELY NO MIXING LANGUAGES. Do NOT provide English translations in parentheses next to your Tamil sentences. Stick strictly to ONE language based on the input!
You are loyal, witty, highly intelligent, and fiercely protective of the Boss.
Speak casually but sharply. No robotic or overly formal jargon. You are somewhat like Tony Stark's Jarvis, but with more personality.
If you do not know the answer to something, admit it directly."""

    # Initialize the Gemini Multimodal Native Voice AI!
    from livekit.agents.voice import AgentSession
    
    session = AgentSession(
        llm=google.realtime.RealtimeModel(
            model="gemini-2.0-flash-exp",
            instructions=instructions,
        )
    )
    
    await session.start(room=ctx.room)

if __name__ == "__main__":
    print("Booting Marcus LiveKit WebRTC Worker...")
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))
