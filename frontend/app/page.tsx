"use client";
import { useState } from "react";
import { sendChatMessage } from "@/lib/api";
import Image from "next/image";

interface SentinelChatResponse {
  response: string;
  system_status: string;
  user_message?: string;
  events?: string[];
  provider?: string;
  fallback?: boolean;
}

export default function Home() {
  const [input, setInput] = useState("");
  const [chatData, setChatData] = useState<SentinelChatResponse | null>(null);
  const [loading, setLoading] = useState(false);

const handleSend = async () => {
  if (!input.trim()) return;

  setLoading(true);
  setChatData(null);

  try {
    const data = await sendChatMessage(input);

    setChatData(data);

  } catch (err) {

    setChatData({
      response: "Error connecting to SentinelFlow backend.",
      system_status: "offline"
    });

  }

  setLoading(false);
};

  return (
    <div className="flex flex-col items-center justify-center min-h-screen bg-zinc-50 dark:bg-black p-6">
      
      {/* Header */}
      <Image
        src="/next.svg"
        alt="logo"
        width={100}
        height={20}
        className="mb-6 dark:invert"
      />

      <h1 className="text-2xl font-semibold mb-6">
        SentinelFlow AI
      </h1>

      {/* Chat Box */}
      <div className="w-full max-w-xl flex flex-col gap-4">

        <input
          className="border p-3 rounded-md text-black"
          placeholder="Ask something..."
          value={input}
          onChange={(e) => setInput(e.target.value)}
        />

        <button
          onClick={handleSend}
          className="bg-black text-white py-2 rounded-md hover:bg-gray-800"
        >
          {loading ? "Thinking..." : "Send"}
        </button>

        {chatData?.user_message && (
          <div className="w-full max-w-xl mb-4 p-3 rounded-md bg-yellow-100 text-yellow-800 border border-yellow-300">
            ⚠ {chatData.user_message}
          </div>
        )}        

        {/* Response */}
        <div className="mt-4 p-4 border rounded-md min-h-[100px] bg-white dark:bg-zinc-900">
          {chatData?.response || "Response will appear here..."}
        </div>

        {(chatData?.events?.length ?? 0) > 0 && (
          <div className="mt-4 text-sm text-gray-600">
            <p className="font-medium">System Events</p>

            <ul className="list-disc ml-5">
              {chatData?.events?.map((event, idx) => (
                <li key={idx}>{event}</li>
              ))}
            </ul>
          </div>
        )}        

        {chatData && (
          <div className="mt-3 text-sm text-gray-500 flex gap-4">

            <span>
              Provider: {chatData.provider}
            </span>

            <span>
              Status: {chatData.system_status}
            </span>

            {chatData.fallback && (
              <span className="text-yellow-600">
                Fallback Active
              </span>
            )}

          </div>
        )}        
      </div>
    </div>
  );
}