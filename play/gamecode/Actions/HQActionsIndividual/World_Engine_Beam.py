async def world_engine_beam(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.number:
        if primary_player.check_is_unit_at_pos(planet_pos, unit_pos):
            self.action_object.misc_target_unit = (planet_pos, unit_pos)
            primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos, "red")
            health_remaining = primary_player.get_health_given_pos(planet_pos, unit_pos)
            health_remaining = health_remaining - primary_player.get_damage_given_pos(planet_pos, unit_pos)
            self.choices_available = []
            for i in range(health_remaining):
                self.choices_available.append(str(i + 1))
            self.choice_context = "Amount of damage (WEB)"
            self.name_player_making_choices = primary_player.name_player
            self.resolving_search_box = True
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not a unit.")
