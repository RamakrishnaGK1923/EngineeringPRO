import { Bot, SendHorizontal, Sparkles, UserRound } from "lucide-react";
import { useState } from "react";
import { postChat } from "../api/client.js";
import DataTable from "../components/DataTable.jsx";
import PageHeader from "../components/PageHeader.jsx";

const suggestions = [
  "Show branch wise students count",
  "First year CSE count",
  "Second year ECE students",
  "Show placement stats by branch",
  "Who is the college topper?",
  "Show highest package details",
  "List students with backlogs",
  "Show overdue library books",
  "Show CGPA distribution",
  "Show attendance analysis by branch"
];

export default function Assistant() {
  const [message, setMessage] = useState("");
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const submit = async (event) => {
    event.preventDefault();
    await sendMessage(message);
  };

  const sendMessage = async (value) => {
    const text = value.trim();
    if (!text || loading) return;
    setHistory((items) => [...items, { role: "user", content: text }]);
    setMessage("");
    setLoading(true);
    setError("");
    try {
      const response = await postChat(text);
      setHistory((items) => [
        ...items,
        {
          role: "assistant",
          content: response.answer,
          meta: `${response.agent} | ${response.skills.join(", ")}`,
          sql: response.sql,
          data: response.data
        }
      ]);
    } catch (err) {
      setError(err.response?.data?.detail || err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <>
      <PageHeader title="AI Assistant" subtitle="Ask live ERP questions with safe database-backed answers and guided prompt orchestration." />
      <div className="flex h-[calc(100vh-113px)] flex-col p-5 lg:p-8">
        <div className="panel flex-1 space-y-4 overflow-y-auto rounded p-5">
          {history.length === 0 && (
            <div className="grid h-full place-items-center">
              <div className="max-w-xl text-center">
                <div className="mx-auto grid h-14 w-14 place-items-center rounded bg-ink text-white shadow-lg shadow-slate-300">
                  <Sparkles size={22} />
                </div>
                <h2 className="mt-4 text-xl font-semibold text-ink">Ask the ERP assistant</h2>
                <p className="mt-2 text-sm leading-6 text-slate-500">Use the common questions below for instant database-backed answers, or type a custom academic query.</p>
              </div>
            </div>
          )}
          {history.map((item, index) => (
            <div key={index} className={`flex gap-3 ${item.role === "user" ? "justify-end" : "justify-start"}`}>
              {item.role !== "user" && (
                <div className="grid h-9 w-9 shrink-0 place-items-center rounded bg-teal text-white">
                  <Bot size={17} />
                </div>
              )}
              <div className={`max-w-4xl rounded px-4 py-3 text-sm shadow-sm ${item.role === "user" ? "bg-ink text-white" : "bg-mist text-slate-700"}`}>
                <p className="whitespace-pre-wrap leading-6">{item.content}</p>
                {item.sql && (
                  <pre className="mt-3 overflow-x-auto rounded border border-line bg-white p-3 text-xs text-slate-700">
                    <code>{item.sql}</code>
                  </pre>
                )}
                {item.data?.length > 0 && (
                  <div className="mt-3 overflow-hidden rounded bg-white">
                    <DataTable rows={item.data} />
                  </div>
                )}
                {item.meta && <p className="mt-2 text-xs text-slate-500">{item.meta}</p>}
              </div>
              {item.role === "user" && (
                <div className="grid h-9 w-9 shrink-0 place-items-center rounded bg-coral text-white">
                  <UserRound size={17} />
                </div>
              )}
            </div>
          ))}
          {loading && <div className="w-fit rounded bg-mist px-4 py-3 text-sm text-slate-500">Thinking...</div>}
          {error && <div className="rounded border border-red-200 bg-red-50 px-4 py-3 text-sm font-medium text-red-700">{error}</div>}
        </div>
        <div className="mt-4 overflow-x-auto">
          <div className="flex min-w-max gap-2">
            {suggestions.map((question) => (
              <button
                key={question}
                onClick={() => sendMessage(question)}
                disabled={loading}
                className="rounded border border-line bg-white px-3 py-2 text-sm font-medium text-slate-700 shadow-sm hover:border-teal hover:text-teal disabled:opacity-50"
              >
                {question}
              </button>
            ))}
          </div>
        </div>
        <form onSubmit={submit} className="mt-4 flex gap-3">
          <input
            value={message}
            onChange={(event) => setMessage(event.target.value)}
            className="min-w-0 flex-1 rounded border border-line bg-white px-4 py-3 text-sm shadow-sm outline-none focus:border-teal focus:ring-2 focus:ring-teal/20"
            placeholder="Ask: show branch wise placement stats"
          />
          <button className="grid h-12 w-12 place-items-center rounded bg-coral text-white shadow-lg shadow-orange-200 transition hover:brightness-95 disabled:opacity-50" disabled={loading} title="Send message">
            <SendHorizontal size={18} />
          </button>
        </form>
      </div>
    </>
  );
}
