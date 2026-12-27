export function notFound(req, res) {
  res.status(404).json({
    error: "not_found",
    message: "Risorsa non trovata.",
  });
}

// Express riconosce il gestore degli errori dai quattro parametri.
// eslint-disable-next-line no-unused-vars
export function errorHandler(err, req, res, next) {
  if (err.type === "entity.parse.failed") {
    return res.status(400).json({
      error: "bad_request",
      message: "Il corpo della richiesta non è un JSON valido.",
    });
  }

  console.error(err);
  return res.status(500).json({
    error: "internal_error",
    message: "Si è verificato un errore interno del server.",
  });
}
