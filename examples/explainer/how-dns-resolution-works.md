---
type: concept
description: "How a name such as example.org becomes an IP address, step by step"
---
# How DNS resolution works

A program that wants to reach `example.org` needs an IP address. The
resolver on the machine asks a chain of name servers until one of them knows
the answer, and every answer is cached for a time the owner sets.

![[dns-resolution.svg]]

## How it fits together

1. The application asks the stub resolver of the operating system.
2. The stub resolver checks its cache and, on a miss, asks the recursive
   resolver, usually run by the network or the provider.
3. The recursive resolver asks a root server, which answers with the
   servers for the top-level domain (`.org`).
4. It asks a server of that top-level domain, which answers with the
   authoritative servers for `example.org`.
5. It asks an authoritative server, which answers with the record itself.
6. The recursive resolver caches the record and returns it to the stub
   resolver, which hands it to the application.

## Things to know

- Each record carries a time to live (TTL). A cache must drop the record
  when it runs out.
- Only the authoritative server holds the truth; every other server holds a
  copy that may be out of date until its TTL ends.
- A negative answer ("this name does not exist") is cached too.

## Sources

- RFC 1034, Domain Names: Concepts and Facilities.
- RFC 1035, Domain Names: Implementation and Specification.
