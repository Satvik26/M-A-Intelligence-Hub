import './globals.css';
import type { Metadata } from 'next';
import { Outfit } from 'next/font/google';

const outfit = Outfit({
  subsets: ['latin'],
  variable: '--font-outfit',
  display: 'swap',
});

export const metadata: Metadata = {
  title: 'DeepTree | M&A Intelligence Hub',
  description: 'Production-Grade AI Target Screening Platform',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body
        suppressHydrationWarning
        className={`${outfit.variable} font-sans antialiased min-h-screen bg-[#f8fafc]`}
      >
        {children}
      </body>
    </html>
  );
}
