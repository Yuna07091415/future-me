import React, { useEffect } from 'react';
import { X, Download, Smartphone } from 'lucide-react';
import { useApp } from '../context/AppContext';

export default function QrZoomModal({ isOpen, onClose }) {
  const { t } = useApp();

  useEffect(() => {
    const handleEsc = (e) => {
      if (e.key === 'Escape') onClose();
    };
    if (isOpen) {
      document.addEventListener('keydown', handleEsc);
      document.body.style.overflow = 'hidden';
    }
    return () => {
      document.removeEventListener('keydown', handleEsc);
      document.body.style.overflow = '';
    };
  }, [isOpen, onClose]);

  if (!isOpen) return null;

  return (
    <div className="qr-lightbox-backdrop" onClick={onClose}>
      <div className="qr-lightbox-card" onClick={(e) => e.stopPropagation()}>
        <button
          type="button"
          className="qr-lightbox-close"
          onClick={onClose}
          aria-label="Close"
        >
          <X size={20} />
        </button>

        <div className="qr-lightbox-badge">
          <Smartphone size={14} />
          <span>{t('qrBadge')}</span>
        </div>

        <h3 className="qr-lightbox-title">{t('qrTitle')}</h3>

        <div className="qr-lightbox-img-wrap">
          <img
            src="/qr-code.png"
            alt="FUTURE ME QR Code — https://futureme7.netlify.app"
            className="qr-lightbox-img"
          />
        </div>

        <p className="qr-lightbox-url">https://futureme7.netlify.app</p>

        <a
          href="/qr-code.png"
          download="future-me-qr.png"
          className="btn-editorial-primary"
          style={{ width: '100%' }}
        >
          <Download size={16} />
          <span>{t('qrDownload')}</span>
        </a>
      </div>
    </div>
  );
}
