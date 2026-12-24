PREFIX iomt: <https://w3id.org/iomt-o/>
PREFIX sosa: <http://www.w3.org/ns/sosa/>
PREFIX ssn: <http://www.w3.org/ns/ssn/>
PREFIX obo: <http://purl.obolibrary.org/obo/>
INSERT { ?dev iomt:recommendedFor ?d } WHERE {
  ?dev a iomt:Connected-Medical-Device ; iomt:hasType ?t ; sosa:hosts ?ms . ?ms ssn:implements ?svc .
  ?svc iomt:Qos ?q ; iomt:applicableFor ?d .
  FILTER(STR(?t) = "Wearable" && STR(?q) = "High") }
