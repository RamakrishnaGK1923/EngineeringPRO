import axios from "axios";

export const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || "http://localhost:8000",
  timeout: 20000
});

export const getData = async (path) => {
  const { data } = await api.get(path);
  return data.data ?? data;
};

export const postChat = async (message) => {
  const { data } = await api.post("/chatbot", { message });
  return data;
};
