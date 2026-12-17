async def even_the_odds(self, name, game_update_string, primary_player, secondary_player, player_owning_card, other_player, card_chosen, planet_pos, unit_pos, attachment_pos):
    if not self.action_object.chosen_first_card:
        self.action_object.misc_player_storage = player_owning_card.get_number()
        player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
        await self.send_update_message(card_chosen.get_name() + " chosen")
        self.action_object.misc_target_attachment = (planet_pos, unit_pos, attachment_pos)
        self.action_object.chosen_first_card = True
