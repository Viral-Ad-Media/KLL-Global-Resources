import type { MetadataRoute } from 'next';
import { SITE_NAME } from '@/lib/seo';

// Web app manifest: name and icons used when the site is added to a phone's home screen.
export const dynamic = 'force-static';

export default function manifest(): MetadataRoute.Manifest {
  return {
    name: SITE_NAME,
    short_name: 'KLL Global',
    description: 'Supply chain inspection, procurement and assurance from Houston, Texas.',
    start_url: '/',
    display: 'browser',
    background_color: '#ffffff',
    theme_color: '#283d62',
    icons: [
      { src: '/icon-192.png', sizes: '192x192', type: 'image/png', purpose: 'any' },
      { src: '/icon.png', sizes: '512x512', type: 'image/png', purpose: 'any' },
      { src: '/icon-maskable-512.png', sizes: '512x512', type: 'image/png', purpose: 'maskable' },
    ],
  };
}
