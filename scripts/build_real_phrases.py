#!/usr/bin/env python3
"""
Build a bank of real, currently used Spanish phrases (medium difficulty).
No template mash-ups — only natural lines you'd actually hear/say.
"""
from __future__ import annotations

import json
from pathlib import Path

# (spanish, english, tags)
# Neutral contemporary Spanish (Spain + LatAm common forms; avoid rare regional slang).
PHRASES: list[tuple[str, str, list[str]]] = [
    # —— Requests & softeners ——
    ("¿Me podrías echar una mano con esto un momento?", "Could you give me a hand with this for a moment?", ["request"]),
    ("Si no te importa, ¿me pasas la sal?", "If you don't mind, could you pass the salt?", ["request"]),
    ("¿Te importaría bajar un poco la música?", "Would you mind turning the music down a bit?", ["request"]),
    ("¿Me dejas mirar un segundo?", "Can I take a quick look?", ["request"]),
    ("Cuando puedas, ¿me mandas el archivo?", "When you can, will you send me the file?", ["request", "work"]),
    ("No hace falta que vengas si estás liado.", "You don't need to come if you're swamped.", ["request"]),
    ("¿Me podrías repetir eso un poco más despacio?", "Could you repeat that a bit more slowly?", ["request"]),
    ("Perdona que te interrumpa, ¿tienes un minuto?", "Sorry to interrupt — do you have a minute?", ["request"]),
    ("¿Me echas un vistazo a este mensaje antes de enviarlo?", "Can you glance at this message before I send it?", ["request"]),
    ("Si no es molestia, ¿me dejas el cargador?", "If it's no trouble, can I borrow the charger?", ["request"]),
    ("¿Podemos dejarlo para mañana? Hoy no me da la vida.", "Can we leave it for tomorrow? I can't fit it in today.", ["request"]),
    ("¿Me confirmas cuando lo tengas listo?", "Will you confirm when you have it ready?", ["request"]),
    ("¿Te viene bien si te llamo más tarde?", "Does it work if I call you later?", ["request"]),
    ("¿Me dejas terminar la frase?", "Let me finish the sentence?", ["request"]),
    ("¿Puedes hablar un poco más alto? Casi no te oigo.", "Can you speak a little louder? I can barely hear you.", ["request"]),

    # —— Opinions & reactions ——
    ("La verdad es que no estoy del todo convencido.", "Honestly, I'm not entirely convinced.", ["opinion"]),
    ("A mí me parece bien, siempre y cuando acabemos a tiempo.", "Works for me, as long as we finish on time.", ["opinion"]),
    ("No me convence del todo esa explicación.", "That explanation doesn't fully convince me.", ["opinion"]),
    ("Tienes razón en parte, pero no del todo.", "You're partly right, but not entirely.", ["opinion"]),
    ("Me da la impresión de que algo no cuadra.", "I get the feeling something doesn't add up.", ["opinion"]),
    ("Sinceramente, esperaba algo mejor.", "Honestly, I expected something better.", ["opinion"]),
    ("Desde mi punto de vista, vale la pena intentarlo.", "From my point of view, it's worth trying.", ["opinion"]),
    ("No estoy de acuerdo con cómo se manejó esto.", "I don't agree with how this was handled.", ["opinion"]),
    ("Me parece una exageración, con todo respeto.", "It seems like an exaggeration, with all due respect.", ["opinion"]),
    ("Al final del día, lo que importa es que salga bien.", "At the end of the day, what matters is that it turns out well.", ["opinion"]),
    ("No es para tanto; se puede arreglar.", "It's not that big a deal; it can be fixed.", ["opinion"]),
    ("Me da igual lo que digan los demás.", "I don't care what other people say.", ["opinion"]),
    ("Creo que nos estamos complicando la vida.", "I think we're overcomplicating things.", ["opinion"]),
    ("No me hace mucha gracia la idea.", "I'm not too keen on the idea.", ["opinion"]),
    ("Me parece razonable lo que propones.", "What you're proposing seems reasonable.", ["opinion"]),

    # —— Plans & time ——
    ("¿Qué te parece si lo dejamos para la semana que viene?", "How about we leave it for next week?", ["plans"]),
    ("En cuanto llegue a casa, te llamo.", "As soon as I get home, I'll call you.", ["plans"]),
    ("Vamos a quedar a las ocho delante del cine.", "We'll meet at eight in front of the movie theater.", ["plans"]),
    ("Si quieres, te dejo en casa al volver.", "If you want, I can drop you off on the way back.", ["plans"]),
    ("No veo la hora de que lleguen las vacaciones.", "I can't wait for vacation to get here.", ["plans"]),
    ("Llevo semanas intentando sacar tiempo para esto.", "I've been trying for weeks to make time for this.", ["plans"]),
    ("Hoy no me apetece nada salir.", "I don't feel like going out at all today.", ["plans"]),
    ("¿Te apetece que organicemos algo el sábado?", "Do you feel like organizing something for Saturday?", ["plans"]),
    ("Si no llueve, salimos por la mañana.", "If it doesn't rain, we'll go out in the morning.", ["plans"]),
    ("Todavía no he decidido si voy o no.", "I still haven't decided whether I'm going or not.", ["plans"]),
    ("Me pillaste en mal momento; ¿te devuelvo la llamada?", "You caught me at a bad time — can I call you back?", ["plans"]),
    ("Dejémoslo por hoy y mañana lo retomamos.", "Let's leave it for today and pick it up tomorrow.", ["plans"]),
    ("¿Te viene bien el jueves por la tarde?", "Does Thursday afternoon work for you?", ["plans"]),
    ("A lo mejor llego un poco tarde por el tráfico.", "I might be a bit late because of traffic.", ["plans"]),
    ("No creo que me dé tiempo antes de las cinco.", "I don't think I'll have time before five.", ["plans"]),

    # —— Work / school (current usage) ——
    ("¿Podemos retrasar la reunión media hora?", "Can we push the meeting back half an hour?", ["work"]),
    ("Tengo que entregar el informe antes del mediodía.", "I have to turn in the report before noon.", ["work"]),
    ("No pude entrar a la videollamada por un fallo técnico.", "I couldn't get into the video call because of a technical glitch.", ["work"]),
    ("¿Me pasas la versión actualizada del archivo?", "Can you send me the updated version of the file?", ["work"]),
    ("El cliente pidió un cambio de última hora.", "The client asked for a last-minute change.", ["work"]),
    ("Estamos cortos de personal esta semana.", "We're short-staffed this week.", ["work"]),
    ("Voy a tener que quedarme hasta tarde.", "I'm going to have to stay late.", ["work"]),
    ("¿Me incluyes en la cadena de correos?", "Can you include me on the email thread?", ["work"]),
    ("Todavía estoy esperando respuesta del proveedor.", "I'm still waiting for a reply from the supplier.", ["work"]),
    ("No me da tiempo a revisarlo todo antes de la presentación.", "I don't have time to review everything before the presentation.", ["work"]),
    ("¿Quién se encarga de preparar la agenda?", "Who's taking care of preparing the agenda?", ["work"]),
    ("Acabo de reenviar el enlace por si no te llegó.", "I just resent the link in case you didn't get it.", ["work"]),
    ("¿Estás en silencio o se te cortó el audio?", "Are you on mute, or did your audio drop?", ["work"]),
    ("¿Me puedes compartir pantalla un segundo?", "Can you share your screen for a second?", ["work"]),
    ("Lo dejé en el chat del equipo.", "I left it in the team chat.", ["work"]),
    ("¿Tienes un hueco mañana para hablarlo?", "Do you have a slot tomorrow to talk it through?", ["work"]),
    ("Me pidieron que cubriera el turno de alguien.", "They asked me to cover someone else's shift.", ["work"]),
    ("Vamos a tener que recortar un poco el presupuesto.", "We're going to have to trim the budget a bit.", ["work"]),
    ("No me había llegado la invitación al calendario.", "I hadn't gotten the calendar invite.", ["work"]),
    ("¿Me mandas un resumen por escrito, por favor?", "Can you send me a written summary, please?", ["work"]),

    # —— Digital / everyday modern ——
    ("Te escribo por aquí porque no me cojes el teléfono.", "I'm texting because you're not picking up the phone.", ["digital"]),
    ("¿Me pasas la ubicación por el chat?", "Can you send me the location in the chat?", ["digital"]),
    ("Se me ha colgado el móvil otra vez.", "My phone froze again.", ["digital"]),
    ("No me carga la página; ¿te pasa a ti también?", "The page won't load — is it happening to you too?", ["digital"]),
    ("Acabo de ver tu mensaje; ahora te contesto con calma.", "I just saw your message; I'll reply properly in a minute.", ["digital"]),
    ("¿Estás en línea un momento?", "Are you online for a second?", ["digital"]),
    ("Te dejé un audio porque era más rápido.", "I left you a voice note because it was faster.", ["digital"]),
    ("No me llega la verificación por SMS.", "I'm not getting the SMS verification.", ["digital"]),
    ("¿Me agregas al grupo, por favor?", "Can you add me to the group, please?", ["digital"]),
    ("Borra eso antes de que lo vea alguien.", "Delete that before someone sees it.", ["digital"]),
    ("Lo busqué en internet y salen mil opiniones distintas.", "I looked it up online and there are a thousand different opinions.", ["digital"]),
    ("¿Me pasas el enlace otra vez? Se me perdió.", "Send me the link again? I lost it.", ["digital"]),
    ("Tengo la batería al cinco por ciento.", "My battery's at five percent.", ["digital"]),
    ("No me funciona el Wi‑Fi de la casa.", "The home Wi‑Fi isn't working for me.", ["digital"]),
    ("¿Te llegó el correo o se fue a spam?", "Did you get the email, or did it go to spam?", ["digital"]),

    # —— Feelings & soft conflict ——
    ("No te lo tomes a mal, pero no estoy de acuerdo.", "Don't take this the wrong way, but I don't agree.", ["feelings"]),
    ("No es que no quiera; es que ahora mismo no puedo.", "It's not that I don't want to; it's that I can't right now.", ["feelings"]),
    ("Me cuesta creerlo todavía.", "I'm still having a hard time believing it.", ["feelings"]),
    ("Me quedé sin palabras cuando me lo contaron.", "I was speechless when they told me.", ["feelings"]),
    ("No me siento cómodo hablando de eso aquí.", "I don't feel comfortable talking about that here.", ["feelings"]),
    ("Me da vergüenza admitirlo, pero no lo sabía.", "I'm embarrassed to admit it, but I didn't know.", ["feelings"]),
    ("Si te soy sincero, no lo veo tan claro.", "If I'm honest with you, I don't see it that clearly.", ["feelings"]),
    ("No quiero que se malinterprete mi silencio.", "I don't want my silence to be misread.", ["feelings"]),
    ("Me equivoqué y lo asumo.", "I was wrong and I own it.", ["feelings"]),
    ("No hace falta que te disculpes tanto; no pasa nada.", "You don't need to apologize so much; it's fine.", ["feelings"]),
    ("Me pilló por sorpresa tu reacción.", "Your reaction caught me off guard.", ["feelings"]),
    ("Estoy entre la espada y la pared con esto.", "I'm between a rock and a hard place with this.", ["feelings"]),
    ("No quiero presionarte, pero necesito una respuesta.", "I don't want to pressure you, but I need an answer.", ["feelings"]),
    ("Si cambias de opinión, aquí estoy.", "If you change your mind, I'm here.", ["feelings"]),
    ("Me costó mucho pedir ayuda.", "It was hard for me to ask for help.", ["feelings"]),

    # —— Realizations & memory ——
    ("No me di cuenta de que la reunión era hoy.", "I didn't realize the meeting was today.", ["memory"]),
    ("Se me olvidó por completo avisar.", "I completely forgot to let anyone know.", ["memory"]),
    ("Ahora caigo: por eso no me contestabas.", "It just clicked — that's why you weren't answering.", ["memory"]),
    ("No me había fijado en ese detalle.", "I hadn't noticed that detail.", ["memory"]),
    ("¿Te acuerdas de dónde dejamos las llaves?", "Do you remember where we left the keys?", ["memory"]),
    ("Me sonaba de algo, pero no sabía de qué.", "It rang a bell, but I didn't know from where.", ["memory"]),
    ("Acabo de darme cuenta de que dejé el móvil en casa.", "I just realized I left my phone at home.", ["memory"]),
    ("No había caído en que era feriado.", "It hadn't occurred to me that it was a holiday.", ["memory"]),
    ("Llevo un rato dándole vueltas y no salgo de dudas.", "I've been turning it over for a while and I'm still unsure.", ["memory"]),
    ("Me suena, pero no sabría decirte el nombre.", "It sounds familiar, but I couldn't tell you the name.", ["memory"]),

    # —— Conditionals & hypotheticals people actually say ——
    ("Si hubiera sabido, te habría avisado antes.", "If I had known, I would have told you sooner.", ["conditional"]),
    ("Si tuviera más tiempo, lo haría yo mismo.", "If I had more time, I'd do it myself.", ["conditional"]),
    ("¿Qué harías tú en mi lugar?", "What would you do in my place?", ["conditional"]),
    ("Si no fuera por el tráfico, ya estaríamos allí.", "If it weren't for the traffic, we'd already be there.", ["conditional"]),
    ("Te lo prestaría si no lo necesitara yo también.", "I'd lend it to you if I didn't need it too.", ["conditional"]),
    ("Si me lo hubieras pedido, te habría ayudado sin problema.", "If you'd asked me, I would have helped you no problem.", ["conditional"]),
    ("Me gustaría ir, pero no creo que pueda.", "I'd like to go, but I don't think I can.", ["conditional"]),
    ("Si sigues así, te vas a agotar.", "If you keep this up, you're going to burn out.", ["conditional"]),
    ("Aunque llueva, salgo igual: ya lo tengo planeado.", "Even if it rains, I'm still going — I've already planned it.", ["conditional"]),
    ("Si te sirve de consuelo, a mí me pasó lo mismo.", "If it's any comfort, the same thing happened to me.", ["conditional"]),

    # —— Everyday logistics ——
    ("¿Cuánto se tarda en llegar al centro en metro?", "How long does it take to get downtown by metro?", ["logistics"]),
    ("¿Aceptan tarjeta o solo efectivo?", "Do they take cards or cash only?", ["logistics"]),
    ("Me cobraron de más en la cuenta.", "They overcharged me on the bill.", ["logistics"]),
    ("¿Me podrías indicar dónde está la parada del bus?", "Could you point me to the bus stop?", ["logistics"]),
    ("El paquete todavía no me ha llegado.", "The package still hasn't arrived.", ["logistics"]),
    ("¿Hasta qué hora abren hoy?", "What time do they close today?", ["logistics"]),
    ("Hay que sacar número y esperar turno.", "You have to take a number and wait your turn.", ["logistics"]),
    ("¿Me guardas un sitio? Vuelvo en cinco minutos.", "Can you hold my spot? I'll be back in five minutes.", ["logistics"]),
    ("No encuentro aparcamiento por ninguna parte.", "I can't find parking anywhere.", ["logistics"]),
    ("¿Me haces el favor de firmar aquí?", "Could you do me a favor and sign here?", ["logistics"]),
    ("La fila no se mueve nada.", "The line isn't moving at all.", ["logistics"]),
    ("¿Viene incluido el servicio o va aparte?", "Is the tip included or is it separate?", ["logistics"]),
    ("Me equivoqué de dirección por completo.", "I got the address completely wrong.", ["logistics"]),
    ("¿Hay Wi‑Fi para clientes?", "Is there Wi‑Fi for customers?", ["logistics"]),
    ("¿Me puedes hacer una factura, por favor?", "Can you make me a receipt/invoice, please?", ["logistics"]),

    # —— Social ——
    ("Hacía mucho que no nos veíamos.", "It had been a long time since we saw each other.", ["social"]),
    ("Me lo pasé genial anoche; gracias por invitarme.", "I had a great time last night — thanks for inviting me.", ["social"]),
    ("No pude ir porque me sentía fatal.", "I couldn't go because I felt awful.", ["social"]),
    ("¿Me presentas a tus amigos?", "Will you introduce me to your friends?", ["social"]),
    ("No hace falta que traigas nada; ya está todo listo.", "You don't need to bring anything; everything's already set.", ["social"]),
    ("Me dio mucha pena no poder acompañarte.", "I was really sorry I couldn't go with you.", ["social"]),
    ("¿Conoces a alguien que recomiende un buen dentista?", "Do you know anyone who can recommend a good dentist?", ["social"]),
    ("Si quieres, pasamos a recogerte.", "If you want, we can swing by and pick you up.", ["social"]),
    ("No te levantes; yo abro.", "Don't get up; I'll get the door.", ["social"]),
    ("¿Os parece si pedimos otra ronda?", "Shall we order another round?", ["social"]),
    ("Me tienes que contar bien lo que pasó.", "You have to tell me properly what happened.", ["social"]),
    ("No te rayes: no es para tanto.", "Don't stress — it's not that serious.", ["social"]),
    ("¿Te parece si cambiamos de tema?", "Mind if we change the subject?", ["social"]),
    ("Me alegra un montón que hayas podido venir.", "I'm so glad you could make it.", ["social"]),
    ("Nos vemos luego, ¡cuídate!", "See you later — take care!", ["social"]),

    # —— Health / energy ——
    ("Apenas he dormido esta noche.", "I barely slept last night.", ["health"]),
    ("Estoy hecho polvo; necesito un respiro.", "I'm wiped out; I need a breather.", ["health"]),
    ("Me está empezando a doler la cabeza.", "My head's starting to hurt.", ["health"]),
    ("Creo que me está contagiando el resfriado.", "I think I'm catching the cold.", ["health"]),
    ("No estoy para salir hoy; mejor me quedo.", "I'm not up for going out today; I'd better stay in.", ["health"]),
    ("¿Te encuentras mejor que ayer?", "Are you feeling better than yesterday?", ["health"]),
    ("Me cuesta concentrarme cuando estoy tan cansado.", "I have a hard time focusing when I'm this tired.", ["health"]),
    ("Voy a tomarme un café o no llego a la tarde.", "I'm going to grab a coffee or I won't make it through the afternoon.", ["health"]),

    # —— Money / practical ——
    ("Eso me salió por un ojo de la cara.", "That cost me an arm and a leg.", ["money"]),
    ("¿Nos dividimos la cuenta a medias?", "Shall we split the bill fifty-fifty?", ["money"]),
    ("No me alcanza este mes si gasto más.", "I can't stretch it this month if I spend more.", ["money"]),
    ("¿Está en oferta o es el precio normal?", "Is it on sale or is that the regular price?", ["money"]),
    ("Me devolvieron el dinero sin problema.", "They refunded me no problem.", ["money"]),
    ("¿Me puedes transferir lo que te debí?", "Can you transfer what I owed you?", ["money"]),
    ("No traigo efectivo encima.", "I don't have cash on me.", ["money"]),
    ("Vale más de lo que pensaba.", "It's worth more than I thought.", ["money"]),

    # —— Current idioms / set phrases still in use ——
    ("No te hagas el loco: sabes de qué hablo.", "Don't play dumb — you know what I'm talking about.", ["idiom"]),
    ("Al final costó un ojo de la cara.", "In the end it cost an arm and a leg.", ["idiom"]),
    ("Más vale prevenir que lamentar.", "Better safe than sorry.", ["idiom"]),
    ("Eso es pan comido para ti.", "That's a piece of cake for you.", ["idiom"]),
    ("Me estás tomando el pelo, ¿verdad?", "You're pulling my leg, right?", ["idiom"]),
    ("Está lloviendo a cántaros.", "It's pouring / raining cats and dogs.", ["idiom"]),
    ("No le des más vueltas: ya está decidido.", "Stop overthinking it — it's already decided.", ["idiom"]),
    ("Estamos en las mismas: nadie sabe qué hacer.", "We're in the same boat: nobody knows what to do.", ["idiom"]),
    ("No hay mal que por bien no venga.", "Every cloud has a silver lining.", ["idiom"]),
    ("Me dejaste con la miel en los labios.", "You left me hanging (wanting more).", ["idiom"]),
    ("Eso me suena a chino.", "That's all Greek to me.", ["idiom"]),
    ("No es oro todo lo que reluce.", "All that glitters is not gold.", ["idiom"]),

    # —— Clarifying & discourse ——
    ("Para que nos entendamos: no es un no definitivo.", "Just so we're clear: it's not a hard no.", ["discourse"]),
    ("No me malinterpretes; solo pido claridad.", "Don't get me wrong; I'm only asking for clarity.", ["discourse"]),
    ("Si te soy franco, no esperaba esa respuesta.", "Frankly, I wasn't expecting that answer.", ["discourse"]),
    ("Lo que pasa es que no me avisaron a tiempo.", "The thing is they didn't tell me in time.", ["discourse"]),
    ("Por si acaso, te dejo el número por escrito.", "Just in case, I'll leave you the number in writing.", ["discourse"]),
    ("En cuanto a eso, todavía no hay novedades.", "As for that, there's no news yet.", ["discourse"]),
    ("Dicho sea de paso, el plazo se adelantó.", "By the way, the deadline was moved up.", ["discourse"]),
    ("Resumiendo: necesitamos una decisión hoy.", "To sum up: we need a decision today.", ["discourse"]),
    ("Corrígeme si me equivoco.", "Correct me if I'm wrong.", ["discourse"]),
    ("¿Me sigues o voy muy rápido?", "Are you with me, or am I going too fast?", ["discourse"]),
    ("Déjame ver si entendí bien.", "Let me see if I understood correctly.", ["discourse"]),
    ("O sea, ¿que no vas a poder venir?", "So you're saying you won't be able to come?", ["discourse"]),
    ("No es por criticar, pero hay una forma más simple.", "Not to criticize, but there's a simpler way.", ["discourse"]),
    ("Con el debido respeto, no comparto esa idea.", "With all due respect, I don't share that view.", ["discourse"]),
    ("Vamos a ser realistas: no da tiempo a hacerlo todo.", "Let's be realistic: there isn't time to do everything.", ["discourse"]),

    # —— More natural medium lines ——
    ("Llevo todo el día dándole vueltas al asunto.", "I've been turning the matter over in my head all day.", ["daily"]),
    ("No me esperaba una respuesta tan rápida.", "I wasn't expecting such a quick reply.", ["daily"]),
    ("¿Me dejas pensarlo un par de días?", "Can you let me think it over for a couple of days?", ["daily"]),
    ("Cuando salgas, ¿puedes tirar la basura?", "When you go out, can you take out the trash?", ["daily"]),
    ("Todavía no me he acostumbrado al nuevo horario.", "I still haven't gotten used to the new schedule.", ["daily"]),
    ("¿Te parece si lo dejamos en un punto medio?", "How about we meet in the middle?", ["daily"]),
    ("No me gusta dejar las cosas a medias.", "I don't like leaving things half-finished.", ["daily"]),
    ("En cuanto tenga novedades, te escribo.", "As soon as I have news, I'll write you.", ["daily"]),
    ("No hace falta que vengas corriendo; no es urgente.", "You don't need to rush over; it's not urgent.", ["daily"]),
    ("Creo que nos estamos desviando del tema.", "I think we're getting off topic.", ["daily"]),
    ("Me da la impresión de que no te lo tomaste bien.", "I get the impression you didn't take it well.", ["daily"]),
    ("Si no te sirve, me dices y buscamos otra solución.", "If it doesn't work for you, tell me and we'll find another solution.", ["daily"]),
    ("No me había percatado de ese detalle.", "I hadn't picked up on that detail.", ["daily"]),
    ("¿Puedes adelantarme un resumen por mensaje?", "Can you send me a quick summary by message?", ["daily"]),
    ("Al final salió mejor de lo que esperábamos.", "In the end it turned out better than we expected.", ["daily"]),
    ("No me había planteado esa posibilidad.", "I hadn't considered that possibility.", ["daily"]),
    ("Si te parece, yo me encargo de la parte técnica.", "If you're good with it, I'll handle the technical side.", ["daily"]),
    ("¿Hay alguna forma de acelerar el proceso?", "Is there any way to speed up the process?", ["daily"]),
    ("No estoy en condiciones de decidirlo ahora mismo.", "I'm not in a position to decide right now.", ["daily"]),
    ("Cuando termines, ¿me mandas una copia?", "When you finish, will you send me a copy?", ["daily"]),
    ("No quiero sonar insistente, pero necesito saber algo.", "I don't want to sound pushy, but I need to know something.", ["daily"]),
    ("Me parece que no estamos en la misma página.", "I think we're not on the same page.", ["daily"]),
    ("Si surge un imprevisto, avísame enseguida.", "If something unexpected comes up, let me know right away.", ["daily"]),
    ("¿Te parece justo lo que están pidiendo?", "Do you think what they're asking is fair?", ["daily"]),
    ("No quiero que se te olvide lo que hablamos.", "I don't want you to forget what we talked about.", ["daily"]),
    ("Me alegra saber que todo salió bien.", "I'm glad to hear everything turned out well.", ["daily"]),
    ("¿Me dejas un minuto para terminar este correo?", "Can you give me a minute to finish this email?", ["daily"]),
    ("Prefiero no precipitarme sin necesidad.", "I'd rather not rush without needing to.", ["daily"]),
    ("No veo inconveniente en probar esa opción.", "I see no problem with trying that option.", ["daily"]),
    ("¿Podemos retomar esto cuando estemos más calmados?", "Can we pick this up when we're calmer?", ["daily"]),

    # —— Food / going out (natural) ——
    ("¿Pedimos para compartir o cada uno lo suyo?", "Shall we order to share or each get our own?", ["food"]),
    ("¿Me traes la cuenta cuando puedas, por favor?", "Could you bring the check when you can, please?", ["food"]),
    ("Esto no es lo que pedí.", "This isn't what I ordered.", ["food"]),
    ("¿Está muy picante o se puede pedir?", "Is it very spicy, or is it manageable?", ["food"]),
    ("¿Tienen algo sin gluten / sin lactosa?", "Do you have anything gluten-free / lactose-free?", ["food"]),
    ("¿Reservaste mesa o entramos a ver?", "Did you book a table, or should we just walk in?", ["food"]),
    ("Yo invito esta vez; tú invitas la próxima.", "This one's on me; you get the next.", ["food"]),
    ("¿Me pones un café para llevar?", "Can I get a coffee to go?", ["food"]),
    ("La comida tardó una eternidad en salir.", "The food took forever to come out.", ["food"]),
    ("¿Probamos el plato del día?", "Shall we try the daily special?", ["food"]),

    # —— Travel (useful, not textbook baby talk) ——
    ("Perdí la conexión y tuve que esperar tres horas.", "I missed the connection and had to wait three hours.", ["travel"]),
    ("¿Dónde se sacan los billetes de tren?", "Where do you get train tickets?", ["travel"]),
    ("El hotel estaba más lejos del centro de lo que pensaba.", "The hotel was farther from downtown than I thought.", ["travel"]),
    ("¿Me podrías llamar un taxi, por favor?", "Could you call me a taxi, please?", ["travel"]),
    ("Tuve que hacer escala en Madrid.", "I had to connect in Madrid.", ["travel"]),
    ("No encuentro mi puerta de embarque.", "I can't find my boarding gate.", ["travel"]),
    ("¿Este autobús me deja cerca de la plaza?", "Does this bus drop me near the square?", ["travel"]),
    ("Me han extraviado la maleta.", "They've lost my suitcase.", ["travel"]),
    ("¿Hay algún cajero por aquí cerca?", "Is there an ATM around here?", ["travel"]),
    ("¿Me sella el pasaporte aquí o más adelante?", "Do they stamp the passport here or further on?", ["travel"]),

    # —— Learning Spanish meta (useful for the user) ——
    ("¿Cómo se dice esto en español más natural?", "How do you say this in more natural Spanish?", ["learning"]),
    ("¿Se usa mucho esta expresión todavía?", "Is this expression still used a lot?", ["learning"]),
    ("Me suena formal; ¿se dice también en la calle?", "It sounds formal — do people also say it casually?", ["learning"]),
    ("¿Me lo puedes poner en un ejemplo?", "Can you put that in an example for me?", ["learning"]),
    ("No capté la última parte; ¿me la repites?", "I didn't catch the last part; can you repeat it?", ["learning"]),
    ("¿Hablo demasiado lento o se entiende bien?", "Am I speaking too slowly, or is it clear enough?", ["learning"]),
    ("Prefiero practicar frases enteras, no solo palabras.", "I prefer practicing whole phrases, not just words.", ["learning"]),
    ("¿Eso se dice igual en España y en México?", "Is that said the same in Spain and in Mexico?", ["learning"]),

    # —— More workplace / adult life ——
    ("¿Me puedes adelantar un borrador aunque no esté perfecto?", "Can you send me a draft even if it's not perfect?", ["work"]),
    ("Lo subí a la carpeta compartida.", "I uploaded it to the shared folder.", ["work"]),
    ("¿Quedamos en una videollamada o basta con un correo?", "Shall we do a video call, or is email enough?", ["work"]),
    ("No me llegó la notificación del sistema.", "I didn't get the system notification.", ["work"]),
    ("¿Quién tiene la última versión?", "Who has the latest version?", ["work"]),
    ("Hay que priorizar lo urgente y dejar lo demás para después.", "We need to prioritize what's urgent and leave the rest for later.", ["work"]),
    ("¿Me das feedback honesto, sin filtros?", "Can you give me honest feedback, no sugarcoating?", ["work"]),
    ("Esto se sale un poco de mi área, pero lo miro.", "This is a bit outside my area, but I'll look at it.", ["work"]),
    ("¿Podemos acotar el alcance? Si no, no llegamos.", "Can we narrow the scope? Otherwise we won't make it.", ["work"]),
    ("Te dejo comentarios en el documento en vez de por chat.", "I'll leave comments in the doc instead of in chat.", ["work"]),

    # —— Weather / small talk that adults actually use ——
    ("Hoy no apetece ni sacar la basura con este frío.", "With this cold you don't even feel like taking out the trash.", ["smalltalk"]),
    ("Por fin paró de llover.", "It finally stopped raining.", ["smalltalk"]),
    ("Hace un calor que no se aguanta.", "It's unbearably hot.", ["smalltalk"]),
    ("El tiempo no sabe lo que quiere esta semana.", "The weather can't make up its mind this week.", ["smalltalk"]),
    ("Menos mal que traje chaqueta.", "Good thing I brought a jacket.", ["smalltalk"]),

    # —— Agreements / disagreement soft ——
    ("Estoy de acuerdo en lo general, no en los detalles.", "I agree in general, not on the details.", ["agree"]),
    ("Puedo vivir con eso.", "I can live with that.", ["agree"]),
    ("Trato hecho.", "It's a deal.", ["agree"]),
    ("No me opongo, pero con condiciones.", "I'm not against it, but with conditions.", ["agree"]),
    ("Prefiero que lo pensemos un poco más.", "I'd rather we think it over a bit more.", ["agree"]),
    ("Si todos están de acuerdo, tiramos para adelante.", "If everyone's on board, we move ahead.", ["agree"]),
    ("No me cierra del todo, pero lo intento.", "It doesn't fully sit right with me, but I'll try.", ["agree"]),
    ("Me sumo, siempre que no se alargue mucho.", "I'm in, as long as it doesn't drag on.", ["agree"]),

    # —— Apologies / thanks (adult register) ——
    ("Perdona el retraso; el tráfico estaba imposible.", "Sorry for the delay; the traffic was impossible.", ["polite"]),
    ("Te agradezco un montón que te hayas tomado el tiempo.", "I really appreciate you taking the time.", ["polite"]),
    ("Disculpa si soné cortante antes; no era la intención.", "Sorry if I sounded curt earlier; that wasn't the intention.", ["polite"]),
    ("Gracias de antemano por la ayuda.", "Thanks in advance for the help.", ["polite"]),
    ("No sabes cuánto me ayuda esto.", "You have no idea how much this helps me.", ["polite"]),
    ("Perdona la molestia.", "Sorry for the bother.", ["polite"]),
    ("Mil gracias; me salvaste el día.", "Thanks a million — you saved my day.", ["polite"]),

    # —— More requests people use ——
    ("¿Me echas un cable con la mudanza el sábado?", "Can you give me a hand with the move on Saturday?", ["request"]),
    ("¿Me guardas un secreto?", "Can you keep a secret for me?", ["request"]),
    ("¿Me avisas cuando salgas?", "Will you let me know when you leave?", ["request"]),
    ("¿Me recuerdas que compre pan al volver?", "Remind me to buy bread on the way back?", ["request"]),
    ("¿Me dejas tu asiento un segundo? Vuelvo ya.", "Can I take your seat a second? I'll be right back.", ["request"]),
    ("¿Me pasas el contacto de esa persona?", "Can you pass me that person's contact?", ["request"]),
    ("¿Me haces el favor de no decírselo todavía?", "Would you do me a favor and not tell them yet?", ["request"]),

    # —— Storytelling / updates ——
    ("Total, que al final no se hizo nada de lo planeado.", "Anyway, in the end none of what we planned got done.", ["story"]),
    ("Para no hacerte el cuento largo: salió bien.", "To make a long story short: it went well.", ["story"]),
    ("Fíjate lo que me pasó ayer.", "Listen to what happened to me yesterday.", ["story"]),
    ("No te vas a creer lo que me dijeron.", "You're not going to believe what they told me.", ["story"]),
    ("Resulta que el problema era otro.", "Turns out the problem was something else.", ["story"]),
    ("Al final del día estábamos todos agotados.", "By the end of the day we were all exhausted.", ["story"]),
    ("De repente se cortó la luz en todo el edificio.", "Suddenly the power went out in the whole building.", ["story"]),
    ("Encima de todo, se me mojó el teléfono.", "On top of everything, my phone got wet.", ["story"]),

    # —— Boundaries ——
    ("Prefiero no hablar de eso ahora.", "I'd rather not talk about that right now.", ["boundary"]),
    ("Eso se sale de lo que estoy dispuesto a hacer.", "That's beyond what I'm willing to do.", ["boundary"]),
    ("Necesito un poco de espacio para pensarlo.", "I need a little space to think it over.", ["boundary"]),
    ("No me pidas que mienta por ti.", "Don't ask me to lie for you.", ["boundary"]),
    ("Hoy no puedo con más responsabilidades.", "I can't take on more responsibilities today.", ["boundary"]),
    ("Si sigues gritando, se acaba la conversación.", "If you keep yelling, this conversation is over.", ["boundary"]),

    # —— Encouragement / support ——
    ("Ánimo; ya queda poco.", "Hang in there — you're almost there.", ["support"]),
    ("Lo estás haciendo mejor de lo que crees.", "You're doing better than you think.", ["support"]),
    ("Si necesitas desahogarte, aquí estoy.", "If you need to vent, I'm here.", ["support"]),
    ("No estás solo en esto.", "You're not alone in this.", ["support"]),
    ("Un paso a la vez; no hace falta resolverlo todo hoy.", "One step at a time; you don't have to solve it all today.", ["support"]),
    ("Confío en que vas a salir adelante.", "I trust you're going to get through this.", ["support"]),

    # —— Shopping / services ——
    ("¿Me lo pueden envolver para regalo?", "Can you gift-wrap it for me?", ["shopping"]),
    ("¿Tienen este modelo en otra talla?", "Do you have this model in another size?", ["shopping"]),
    ("¿Se puede devolver si no me queda bien?", "Can I return it if it doesn't fit?", ["shopping"]),
    ("Estoy solo mirando, gracias.", "I'm just looking, thanks.", ["shopping"]),
    ("¿Me hace un descuento si llevo los dos?", "Do I get a discount if I take both?", ["shopping"]),
    ("La cola de la caja no avanza.", "The checkout line isn't moving.", ["shopping"]),
    ("¿Dónde está el probador?", "Where's the fitting room?", ["shopping"]),
    ("Me lo llevo.", "I'll take it.", ["shopping"]),

    # —— Neighbors / home ——
    ("Perdona el ruido de antes; ya bajamos el volumen.", "Sorry about the noise earlier; we already turned it down.", ["home"]),
    ("¿Te llegó el aviso del edificio?", "Did you get the building notice?", ["home"]),
    ("Se me ha ido el agua caliente otra vez.", "I've got no hot water again.", ["home"]),
    ("¿Me dejas el taladro un rato?", "Can I borrow the drill for a bit?", ["home"]),
    ("Hay una fuga debajo del fregadero.", "There's a leak under the sink.", ["home"]),
    ("¿A qué hora recogen la basura en este barrio?", "What time do they pick up the trash in this neighborhood?", ["home"]),

    # —— More conversational glue ——
    ("Mira, te soy sincero.", "Look, I'll be straight with you.", ["glue"]),
    ("No me digas eso ahora.", "Don't tell me that now.", ["glue"]),
    ("Ya te digo yo.", "I'm telling you.", ["glue"]),
    ("Ni idea, la verdad.", "No idea, honestly.", ["glue"]),
    ("Pues vaya.", "Well, that sucks. / Oh great.", ["glue"]),
    ("Qué va; no fue para tanto.", "Nah; it wasn't that bad.", ["glue"]),
    ("Eso sí que no.", "Absolutely not. / No way.", ["glue"]),
    ("Ya veremos.", "We'll see.", ["glue"]),
    ("Como digas.", "Whatever you say. / Up to you.", ["glue"]),
    ("Dale, entonces.", "Alright then. / Sounds good then.", ["glue"]),
    ("Hecho.", "Done. / Deal.", ["glue"]),
    ("Ni en broma.", "Not even as a joke. / No way.", ["glue"]),
    ("Ojalá fuera tan fácil.", "If only it were that easy.", ["glue"]),
    ("Qué se le va a hacer.", "What can you do.", ["glue"]),
    ("Así es la vida.", "That's life.", ["glue"]),
    ("No me jodas.", "You're kidding me. (strong)", ["glue", "colloquial"]),
    ("En serio, te lo juro.", "Seriously, I swear.", ["glue"]),
    ("Me estás volviendo loco.", "You're driving me crazy.", ["glue"]),
    ("Déjalo ya.", "Just drop it.", ["glue"]),
    ("Suéltalo de una vez.", "Spit it out already.", ["glue"]),

    # —— Extra authentic medium sentences ——
    ("No me ha quedado claro el último punto.", "The last point still isn't clear to me.", ["daily"]),
    ("¿Me lo puedes explicar con un ejemplo concreto?", "Can you explain it with a concrete example?", ["daily"]),
    ("Esto me viene genial para practicar.", "This is perfect for me to practice with.", ["learning"]),
    ("¿Se nota mucho mi acento?", "Is my accent really noticeable?", ["learning"]),
    ("A veces entiendo todo y a veces no pillo ni la mitad.", "Sometimes I understand everything and sometimes I don't catch half of it.", ["learning"]),
    ("Prefiero que me corrijas cuando me equivoque.", "I'd rather you correct me when I mess up.", ["learning"]),
    ("¿Puedes hablarme como le hablarías a un amigo?", "Can you talk to me the way you'd talk to a friend?", ["learning"]),
    ("Esa frase me va a servir un montón.", "That phrase is going to be really useful for me.", ["learning"]),
    ("Todavía se me traba la lengua con algunas palabras.", "My tongue still gets tied on some words.", ["learning"]),
    ("¿Me grabas un audio para practicar la entonación?", "Can you record me an audio so I can practice the intonation?", ["learning"]),
    ("No me salía la frase en el momento.", "I couldn't get the phrase out in the moment.", ["learning"]),
    ("Me suena natural; me la voy a aprender tal cual.", "It sounds natural; I'm going to learn it as-is.", ["learning"]),
    ("¿Hay una forma más coloquial de decir lo mismo?", "Is there a more colloquial way to say the same thing?", ["learning"]),
    ("Eso en mi país se diría un poco distinto.", "In my country that would be said a bit differently.", ["learning"]),
    ("Me ayuda mucho oír la frase despacio primero.", "It helps me a lot to hear the phrase slowly first.", ["learning"]),

    ("¿Me dejas el asiento junto a la ventana?", "Can I have the seat by the window?", ["travel"]),
    ("¿Este tren para en todas las estaciones?", "Does this train stop at every station?", ["travel"]),
    ("Me han cambiado la puerta de embarque a última hora.", "They changed my gate at the last minute.", ["travel"]),
    ("¿Dónde recojo el equipaje?", "Where do I pick up my bags?", ["travel"]),
    ("¿Hay transporte público a esta hora?", "Is there public transport at this hour?", ["travel"]),
    ("El GPS me está llevando por un camino raro.", "The GPS is taking me on a weird route.", ["travel"]),
    ("¿Me puedes recomendar un sitio decente para comer cerca?", "Can you recommend a decent place to eat nearby?", ["travel"]),
    ("No me funciona la tarjeta en este cajero.", "My card isn't working in this ATM.", ["travel"]),

    ("¿Nos vemos el viernes o lo dejamos en el aire?", "Are we meeting Friday, or are we leaving it open?", ["plans"]),
    ("Si se complica, cancelamos sin drama.", "If it gets complicated, we cancel — no drama.", ["plans"]),
    ("Ponlo en el calendario para que no se nos olvide.", "Put it on the calendar so we don't forget.", ["plans"]),
    ("¿Quedamos en un sitio a mitad de camino?", "Shall we meet somewhere halfway?", ["plans"]),
    ("Llego unos diez minutos tarde; no empecéis sin mí… o sí.", "I'll be about ten minutes late; don't start without me… or do.", ["plans"]),
    ("Si no te escribo antes, nos vemos allí.", "If I don't text before, see you there.", ["plans"]),

    ("El niño se durmió en el sofá.", "The kid fell asleep on the couch.", ["home"]),
    ("¿Bajaste la calefacción al salir?", "Did you turn down the heat when you left?", ["home"]),
    ("Se me quemó la comida por contestar el teléfono.", "I burned the food because I answered the phone.", ["home"]),
    ("¿Quién dejó la luz del pasillo encendida?", "Who left the hallway light on?", ["home"]),
    ("Hay que cambiar el filtro del aire acondicionado.", "We need to change the AC filter.", ["home"]),

    ("No me gusta cuando me cortan a mitad de frase.", "I don't like being cut off mid-sentence.", ["feelings"]),
    ("Necesito que me escuches sin interrumpir un momento.", "I need you to listen without interrupting for a moment.", ["feelings"]),
    ("Me siento pasado por alto en esta conversación.", "I feel overlooked in this conversation.", ["feelings"]),
    ("Gracias por decirlo con tacto.", "Thanks for saying it tactfully.", ["feelings"]),
    ("Me alivia oírte decir eso.", "It relieves me to hear you say that.", ["feelings"]),

    ("¿Me firmas aquí y aquí, por favor?", "Sign here and here, please?", ["logistics"]),
    ("Necesito una copia para mis archivos.", "I need a copy for my records.", ["logistics"]),
    ("¿Cuánto tarda el trámite aproximadamente?", "Roughly how long does the process take?", ["logistics"]),
    ("Me pidieron un documento que no traigo encima.", "They asked for a document I don't have on me.", ["logistics"]),
    ("¿Se puede hacer online o hay que ir en persona?", "Can it be done online or do you have to go in person?", ["logistics"]),

    ("Estoy hasta las narices de la misma excusa.", "I'm fed up with the same excuse.", ["feelings"]),
    ("Me tiene harto este vaivén.", "I'm sick of this back-and-forth.", ["feelings"]),
    ("Hoy no tengo paciencia para tonterías.", "I don't have patience for nonsense today.", ["feelings"]),
    ("Me estás sacando de quicio.", "You're driving me up the wall.", ["feelings"]),
    ("Bajemos un cambio, por favor.", "Let's take it down a notch, please.", ["feelings"]),

    ("¿Me pasas la sal y la pimienta?", "Pass the salt and pepper?", ["food"]),
    ("Está buenísimo; me tienes que pasar la receta.", "It's delicious — you have to give me the recipe.", ["food"]),
    ("Me pido lo mismo que él/ella.", "I'll have the same as him/her.", ["food"]),
    ("¿Me pones un poco más de salsa al lado?", "Can I get a little more sauce on the side?", ["food"]),
    ("La cuenta, por favor, cuando puedas.", "The check, please, whenever you can.", ["food"]),

    ("No me funciona el código QR de la entrada.", "The ticket QR code isn't working for me.", ["logistics"]),
    ("¿Hay descuento para estudiantes o mayores?", "Is there a student or senior discount?", ["logistics"]),
    ("Las entradas se agotaron en minutos.", "Tickets sold out in minutes.", ["logistics"]),
    ("¿Se puede entrar y salir con el mismo boleto?", "Can you leave and come back on the same ticket?", ["logistics"]),

    ("Me parece una buena oportunidad si no te quema.", "It seems like a good opportunity if it doesn't burn you out.", ["opinion"]),
    ("No te cases con la primera idea que se te ocurra.", "Don't marry the first idea that comes to you.", ["opinion"]),
    ("Hay que ver el panorama completo antes de decidir.", "You have to see the full picture before deciding.", ["opinion"]),
    ("A veces lo perfecto es enemigo de lo bueno.", "Sometimes perfect is the enemy of good.", ["opinion"]),
    ("Si funciona, no lo toques… salvo que sea necesario.", "If it works, don't touch it… unless you have to.", ["opinion"]),

    ("¿Me dejas tu paraguas? Te lo devuelvo mañana.", "Can I borrow your umbrella? I'll return it tomorrow.", ["request"]),
    ("¿Me recoges en la esquina de siempre?", "Can you pick me up at the usual corner?", ["request"]),
    ("¿Me avisas si cambian el plan?", "Will you let me know if the plan changes?", ["request"]),
    ("¿Me mandas una foto del letrero para ubicarme?", "Can you send me a photo of the sign so I can find it?", ["request"]),

    ("El examen me salió regular; podría haber estudiado más.", "The exam went so-so; I could have studied more.", ["school"]),
    ("¿Me pasas tus apuntes de la clase de ayer?", "Can you send me your notes from yesterday's class?", ["school"]),
    ("No entiendo este ejercicio ni aunque lo lea diez veces.", "I don't understand this exercise even if I read it ten times.", ["school"]),
    ("¿El profesor subió las notas al campus virtual?", "Did the teacher post the grades on the online portal?", ["school"]),
    ("Mañana tengo presentación y todavía no ensayé en voz alta.", "I have a presentation tomorrow and I still haven't practiced out loud.", ["school"]),

    ("¿Me puedes cubrir un rato? Vuelvo enseguida.", "Can you cover for me a bit? I'll be right back.", ["work"]),
    ("Eso no estaba en el alcance original del proyecto.", "That wasn't in the original project scope.", ["work"]),
    ("¿Quién da el visto bueno final?", "Who gives final approval?", ["work"]),
    ("Hay que alinear expectativas antes de seguir.", "We need to align expectations before continuing.", ["work"]),
    ("Lo dejamos documentado para que no se pierda el contexto.", "We'll document it so the context doesn't get lost.", ["work"]),

    ("No me gusta conducir de noche con lluvia.", "I don't like driving at night in the rain.", ["daily"]),
    ("Se me cerró el carril y tuve que dar un rodeo.", "My lane closed and I had to take a detour.", ["daily"]),
    ("El semáforo se quedó en rojo una eternidad.", "The light stayed red forever.", ["daily"]),
    ("Casi pierdo el autobús por un minuto.", "I almost missed the bus by a minute.", ["daily"]),

    ("¿Me dejas elegir la serie esta noche?", "Can I pick the show tonight?", ["social"]),
    ("Ponlo en pausa; voy a por agua.", "Pause it; I'm getting water.", ["social"]),
    ("Este capítulo se me hizo eterno.", "This episode felt endless to me.", ["social"]),
    ("¿Has visto la última temporada o te hago spoiler sin querer?", "Have you seen the latest season, or am I about to spoil it?", ["social"]),

    ("Me parece una tontería pelear por eso.", "It seems silly to fight over that.", ["opinion"]),
    ("No vale la pena amargarse la tarde.", "It's not worth ruining the afternoon over.", ["opinion"]),
    ("A veces hay que ceder un poco para avanzar.", "Sometimes you have to give a little to move forward.", ["opinion"]),
    ("No todo se soluciona hablando, pero ayuda.", "Not everything is fixed by talking, but it helps.", ["opinion"]),

    ("¿Me firmas el acuse de recibo, por favor?", "Can you sign the acknowledgment of receipt, please?", ["work"]),
    ("El sistema se cayó justo cuando iba a enviar.", "The system went down right when I was about to send.", ["work", "digital"]),
    ("¿Puedes probar en modo incógnito a ver si carga?", "Can you try incognito mode to see if it loads?", ["digital"]),
    ("Borra la caché y prueba otra vez.", "Clear the cache and try again.", ["digital"]),
    ("¿Me compartes el acceso a la carpeta?", "Can you share folder access with me?", ["digital", "work"]),

    ("Hoy me levanté con el pie izquierdo.", "I got up on the wrong side of the bed today.", ["idiom"]),
    ("No le busques tres pies al gato.", "Don't overcomplicate it. / Don't split hairs.", ["idiom"]),
    ("Está hecho un mar de dudas.", "He's full of doubts. / He's all at sea.", ["idiom"]),
    ("Me importa un pepino.", "I couldn't care less.", ["idiom", "colloquial"]),
    ("Se armó un lío de padres y señores.", "It turned into a huge mess.", ["idiom"]),

    ("¿Me dejas tu opinión sincera sobre este texto?", "Can I get your honest opinion on this text?", ["request"]),
    ("Si ves algo raro, dímelo sin filtro.", "If you see anything off, tell me straight.", ["request"]),
    ("No me endulces la respuesta; prefiero la verdad.", "Don't sugarcoat it; I prefer the truth.", ["request"]),

    ("Estoy practicando diez frases nuevas por semana.", "I'm practicing ten new phrases a week.", ["learning"]),
    ("Si no las uso, se me olvidan en dos días.", "If I don't use them, I forget them in two days.", ["learning"]),
    ("Me ayuda oírlas despacio y luego a velocidad normal.", "It helps me to hear them slowly and then at normal speed.", ["learning"]),
    ("Quiero frases de verdad, no de libro infantil.", "I want real phrases, not kids'-book ones.", ["learning"]),
    ("Cuando las entiendo al vuelo, sé que van quedando.", "When I understand them on the fly, I know they're sticking.", ["learning"]),
]


def main() -> None:
    seen: set[str] = set()
    out = []
    for es, en, tags in PHRASES:
        es = es.strip()
        if es in seen:
            continue
        seen.add(es)
        out.append(
            {
                "id": f"p{len(out):04d}",
                "es": es,
                "en": en.strip(),
                "level": "medium",
                "tags": tags,
            }
        )

    dest = Path(__file__).resolve().parents[1] / "src" / "data" / "phrases.json"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"wrote {len(out)} real phrases -> {dest}")


if __name__ == "__main__":
    main()
