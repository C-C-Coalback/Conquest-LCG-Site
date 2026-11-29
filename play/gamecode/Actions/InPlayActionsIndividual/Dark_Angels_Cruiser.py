async def dark_angels_cruiser(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if not self.action_object.chosen_first_card:
        if game_update_string[1] == primary_player.number:
            if primary_player.get_card_given_pos(planet_pos, unit_pos).deepstrike != -1:
                primary_player.set_damage_given_pos(planet_pos, unit_pos, 0)
                primary_player.discard_attachments_from_card(planet_pos, unit_pos)
                card = primary_player.get_card_given_pos(planet_pos, unit_pos)
                primary_player.cards_in_reserve[planet_pos].append(card)
                primary_player.remove_card_from_play(planet_pos, unit_pos, proper_remove=False)
                self.action_cleanup()
