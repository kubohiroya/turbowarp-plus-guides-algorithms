// The wording of the lab. The build writes a translated copy for each other edition.
export const t = (text,...values) => text.replace(/\{(\d)\}/g,(_,i)=>values[i])
