async def nurgling_bomb(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if self.action_object.chosen_first_card:
        if primary_player.get_number() == game_update_string[1]:
            if primary_player.get_card_given_pos(planet_pos, unit_pos).need_to_resolve_nurgling_bomb:
                primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos, "red")
                self.action_object.misc_target_unit = (planet_pos, unit_pos)
                self.choices_available = ["Rout", "Damage"]
                self.choice_context = "Nurgling Bomb Choice:"
                self.name_player_making_choices = primary_player.name_player
