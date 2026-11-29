async def boast_of_strength(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if primary_player.get_number() == player_owning_card.get_number():
        if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
            if primary_player.sacrifice_card_in_play(planet_pos, unit_pos):
                self.action_object.player_with_action = secondary_player.name_player
                self.action_object.chosen_first_card = not self.action_object.chosen_first_card
                await self.send_update_message(self.action_object.player_with_action + " may sacrifice a unit.")
