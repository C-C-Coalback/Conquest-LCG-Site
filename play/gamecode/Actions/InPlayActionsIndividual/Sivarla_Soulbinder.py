async def sivarla_soulbinder(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if not self.action_object.chosen_first_card:
        if game_update_string[1] == primary_player.get_number():
            if primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Cultist"):
                self.action_object.misc_target_unit = (planet_pos, unit_pos)
                self.action_object.chosen_first_card = True
                primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
