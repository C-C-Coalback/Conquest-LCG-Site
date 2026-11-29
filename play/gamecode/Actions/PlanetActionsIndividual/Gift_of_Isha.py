async def gift_of_isha(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    discard = primary_player.get_discard()
    i = len(discard) - 1
    card_found = False
    while i > -1:
        card = primary_player.get_card_in_discard(i)
        if card.get_is_unit() and card.get_faction() == "Eldar":
            card_found = True
            if primary_player.add_card_to_planet(card, chosen_planet, sacrifice_end_of_phase=True) != -1:
                del discard[i]
                primary_player.resolve_played_any_event()
                self.action_cleanup()
            i = -1
        i = i - 1
    if not card_found:
        await self.send_update_message("No valid unit in discard")
