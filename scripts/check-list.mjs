#!/usr/bin/env node
// Keeps the list tidy: every entry has a description, links are unique,
// and entries inside a section are sorted alphabetically.
import { readFileSync } from "node:fs";

const NL = String.fromCharCode(10);
const FENCE = String.fromCharCode(96).repeat(3);
const text = readFileSync(new URL("../README.md", import.meta.url), "utf8");
const lines = text.split(NL);
const problems = [];
const seen = new Map();
const sections = new Map();
let section = "";
let inFence = false;

for (let i = 0; i < lines.length; i += 1) {
  const line = lines[i];
  if (line.trim().startsWith(FENCE)) {
    inFence = !inFence;
    continue;
  }
  if (inFence) continue;
  if (line.startsWith("## ")) {
    section = line.slice(3).trim();
    if (section !== "Contents" && !sections.has(section)) sections.set(section, []);
    continue;
  }
  if (section === "Contents") continue;
  if (!line.startsWith("- [")) continue;
  const openName = line.indexOf("](");
  if (openName < 0) {
    problems.push("line " + (i + 1) + ": malformed entry");
    continue;
  }
  const name = line.slice(3, openName);
  const closeUrl = line.indexOf(")", openName);
  if (closeUrl < 0) {
    problems.push("line " + (i + 1) + ": malformed entry");
    continue;
  }
  const url = line.slice(openName + 2, closeUrl);
  let description = line.slice(closeUrl + 1).trim();
  let j = i + 1;
  while (j < lines.length && lines[j].startsWith("  ") && !lines[j].startsWith("- ") && lines[j].trim()) {
    description = description + " " + lines[j].trim();
    j += 1;
  }
  if (!description || description === "-") {
    problems.push("line " + (i + 1) + ": entry " + name + " has no description");
  }
  if (seen.has(url)) {
    problems.push("line " + (i + 1) + ": duplicate link " + url + " (also line " + seen.get(url) + ")");
  } else {
    seen.set(url, i + 1);
  }
  sections.get(section).push(name.toLowerCase());
}

for (const [name, entries] of sections) {
  for (let i = 1; i < entries.length; i += 1) {
    if (entries[i] < entries[i - 1]) {
      problems.push("section " + name + ": entries are not sorted alphabetically");
      break;
    }
  }
}

if (problems.length) {
  for (const problem of problems) process.stderr.write(problem + NL);
  process.exitCode = 1;
} else {
  process.stdout.write("list ok: " + seen.size + " entries" + NL);
}
