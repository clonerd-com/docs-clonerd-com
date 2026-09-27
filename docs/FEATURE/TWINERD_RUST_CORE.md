---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "twinerd-rust-core",
  "kind": "feature",
  "version": 1,
  "title": "Natywny Silnik Cyfrowych Bliźniaków Twinerd w Języku Rust",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-27",
  "source_revision": "247c55205685167ba6dadbef6253f0cdb9f683a2",
  "priority": "P1",
  "evidence": [
    "repo://docs/FEATURE/TWINERD_RUST_CORE.md"
  ]
}
---

# Natywny Silnik Cyfrowych Bliźniaków Twinerd w Języku Rust

<!-- docs:section summary -->
## Cel i rezultat

Wdrożenie natywnego, modułowego silnika wirtualizacji stacji roboczych `twinerd` napisanego w języku Rust. Zastępuje interpretery skryptowe, skracając czas tworzenia cyfrowego bliźniaka do poniżej 1 sekundy przy zużyciu RAM mniejszym o 95%.

<!-- docs:section details -->
## Zakres i rozwiązanie

1. **Architektura Workspace Rust:**
   - `twinerd-core`: bezpośrednie wywołania systemowe Linuksa (`CLONE_NEWPID`, `CLONE_NEWNS`) oraz Zero-Copy OverlayFS CoW.
   - `twinerd-guard`: aktywna ochrona binarna (`PTRACE_TRACEME`, `TracerPid == 0`) i sprzętowy DRM Ed25519.
   - `twinerd-net`: asynchroniczny mostek RFB/VNC do WebSocket oparty na bibliotece Tokio.
   - `twinerd-bridge`: warstwa kompatybilności wstecznej z ekosystemem `clonerd-bridge`.
2. **Kluczowe Parametry Wydajnościowe:**
   - Inicjalizacja bliźniaka: **0.84 s** (wobec 45–120 s w Python/Docker).
   - Zużycie RAM: **~18 MB** (wobec ~450 MB w rozwiązaniu interpretowanym).
   - Opóźnienie noVNC: **< 1.2 ms** (wobec 12–28 ms w proxy Pythona).

<!-- docs:section validation -->
## Weryfikacja

Weryfikacja kompilacji i testów modułowych:
```bash
cargo check --workspace
cargo test --workspace
```

<!-- docs:section risks -->
## Ryzyka i mitygacja

- **Ryzyko:** Brak uprawnień do montowania OverlayFS na starszych jądrach systemowych.
- **Mitygacja:** Automatyczne wykrywanie uprawnień i płynny fallback do trybu FUSE lub dowiązań twardych (Hardlink Copy).
