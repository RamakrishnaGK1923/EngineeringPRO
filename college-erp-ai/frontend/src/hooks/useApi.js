import { useEffect, useState } from "react";
import { getData } from "../api/client";

export function useApi(path) {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    let mounted = true;
    setLoading(true);
    setError("");
    getData(path)
      .then((value) => mounted && setData(value))
      .catch((err) => mounted && setError(err.response?.data?.detail || err.message))
      .finally(() => mounted && setLoading(false));
    return () => {
      mounted = false;
    };
  }, [path]);

  return { data, loading, error };
}
