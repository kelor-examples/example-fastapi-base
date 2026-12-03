import type { ComponentType, ReactNode } from "react"

// kelor:imports
// kelor:imports:end

const providers: ComponentType<{ children: ReactNode }>[] = [
  // kelor:wrappers
  // kelor:wrappers:end
]

export function Providers({ children }: { children: ReactNode }) {
  return providers.reduceRight(
    // biome-ignore lint/correctness/useJsxKeyInIterable: each provider wraps the next one, so they are never siblings in a list
    (inner, Provider) => <Provider>{inner}</Provider>,
    children,
  )
}
