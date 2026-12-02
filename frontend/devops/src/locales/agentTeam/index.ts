type Catalogue = Record<string, unknown>

const files = import.meta.glob<Catalogue>('./*.json', { eager: true, import: 'default' })

/** Merge every `<key>.<language>.json` of this folder under `agentTeam.<key>`; a folder with some screens only is fine. */
export function agentTeamCatalogue(language: string): Catalogue {
  const merged: Catalogue = {}
  for (const [path, catalogue] of Object.entries(files)) {
    const match = /\/([^/.]+)\.([a-z]+)\.json$/.exec(path)
    if (match && match[2] === language && match[1]) {
      merged[match[1]] = catalogue
    }
  }
  return { agentTeam: merged }
}
