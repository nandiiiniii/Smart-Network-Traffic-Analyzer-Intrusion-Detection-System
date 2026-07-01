import { Link } from "react-router-dom";

export function NotFoundPage() {
  return (
    <main className="flex min-h-screen items-center justify-center bg-slate-950 px-4 text-slate-100">
      <section className="text-center">
        <p className="text-sm text-cyan-300">404</p>
        <h1 className="mt-2 text-3xl font-semibold">Page not found</h1>
        <Link className="mt-6 inline-block rounded-md bg-cyan-400 px-4 py-2 text-sm font-medium text-slate-950" to="/">
          Return to dashboard
        </Link>
      </section>
    </main>
  );
}
