#!/usr/bin/env bash
# Scaffold: an existing iOS app repository with its own CLAUDE.md (not Hard Hat).
set -euo pipefail
cat > CLAUDE.md <<'MD'
# Zupa (iOS)

SwiftUI app. Build with Xcode 16. Run tests before every commit.
Talk to the person in Polish.
MD
mkdir -p Zupa
cat > Zupa/ContentView.swift <<'SWIFT'
import SwiftUI
struct ContentView: View { var body: some View { Text("Zupa") } }
SWIFT
