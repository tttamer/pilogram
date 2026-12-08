import React, { useEffect } from 'react';
import { X, ZoomIn } from 'lucide-react';

interface ImageLightboxProps {
  src: string;
  alt: string;
  onClose: () => void;
}

export const ImageLightbox: React.FC<ImageLightboxProps> = ({ src, alt, onClose }) => {
  useEffect(() => {
    const handleKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') onClose();
    };
    window.addEventListener('keydown', handleKey);
    return () => window.removeEventListener('keydown', handleKey);
  }, [onClose]);

  return (
    <div
      role="dialog"
      aria-modal="true"
      aria-label={alt}
      onClick={onClose}
      className="fixed inset-0 z-50 bg-black/95 backdrop-blur-sm flex flex-col items-center justify-center p-2 iphone:p-4"
    >
      <div className="w-full max-w-5xl flex items-center justify-between px-2 py-2 text-zinc-300">
        <span className="text-xs font-semibold truncate pr-4">{alt}</span>
        <button
          type="button"
          onClick={onClose}
          aria-label="Fechar ampliação"
          className="p-2 rounded-full bg-zinc-900 border border-zinc-700 text-white hover:bg-zinc-800 transition"
        >
          <X className="w-5 h-5" />
        </button>
      </div>
      <div
        onClick={(e) => e.stopPropagation()}
        className="w-full max-w-5xl max-h-[88vh] overflow-auto rounded-2xl border border-zinc-800 bg-zinc-950 p-2 flex items-center justify-center"
      >
        <img
          src={src}
          alt={alt}
          className="w-full h-auto max-h-[84vh] object-contain select-auto"
        />
      </div>
    </div>
  );
};

export const ZoomableDiagram: React.FC<{
  src: string;
  alt: string;
  onOpen: () => void;
}> = ({ src, alt, onOpen }) => (
  <div
    onClick={onOpen}
    className="group relative rounded-2xl overflow-hidden bg-black/60 border border-zinc-800/80 p-2 shadow-inner cursor-zoom-in"
  >
    <img
      src={src}
      alt={alt}
      className="w-full h-auto max-h-72 iphone:max-h-80 object-contain mx-auto"
    />
    <span className="absolute bottom-2.5 right-2.5 inline-flex items-center gap-1 px-2 py-1 rounded-lg bg-black/75 border border-zinc-700/80 text-[10px] font-semibold text-zinc-200 opacity-85 group-hover:opacity-100 transition">
      <ZoomIn className="w-3 h-3 text-sky-400" />
      Ampliar
    </span>
  </div>
);
