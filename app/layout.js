import "./globals.css";

export const metadata = {
  title: "Technischer Gebäude-Kurzcheck",
  description: "Technischer Gebäude-Kurzcheck",
};

export default function RootLayout({ children }) {
  return (
    <html lang="de">
      <body>{children}</body>
    </html>
  );
}
