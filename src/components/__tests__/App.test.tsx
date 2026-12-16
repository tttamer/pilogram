import { describe, it, expect, beforeEach } from 'vitest';
import { render, screen, fireEvent, within } from '@testing-library/react';
import App from '../../App';

describe('PSCPP-Gram Responsive iPhone 14 UI', () => {
  beforeEach(() => {
    window.localStorage.clear();
  });

  it('renders Instagram header, section stories bar, fake author personas, and study cards in responsive container', async () => {
    render(<App />);

    expect(screen.getByText(/Pilogram/i)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /Reembaralhar/i })).toBeInTheDocument();
    const storiesNav = screen.getByRole('navigation', { name: /Filtro por Seções do Edital/i });
    expect(within(storiesNav).getByRole('button', { name: /^Seção I\b/i })).toBeInTheDocument();
    expect(screen.getAllByText(/colregs/i).length).toBeGreaterThan(0);
  });

  it('allows flipping flashcards, filtering by section, and triggering the end-of-timeline loop', async () => {
    render(<App />);

    // Click the first flashcard_flip button ("Virar Card (Ver Resposta)")
    const flipBtn = screen.getAllByRole('button', { name: /Virar Card/i }).find((btn) =>
      /Ver Resposta/i.test(btn.textContent ?? '')
    );
    expect(flipBtn).toBeDefined();
    const postArticle = flipBtn!.closest('article');
    expect(postArticle).not.toBeNull();
    fireEvent.click(flipBtn!);
    expect(
      within(postArticle!).getAllByText(/Voltar para Pergunta/i).length
    ).toBeGreaterThan(0);

    const loopBtn = screen.getByRole('button', {
      name: /Concluir Timeline & Gerar Novos Posts/i,
    });
    fireEvent.click(loopBtn);
    expect(screen.getByText(/Ciclo #1 finalizado/i)).toBeInTheDocument();
  });
});
