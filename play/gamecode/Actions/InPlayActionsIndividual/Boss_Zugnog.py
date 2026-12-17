async def boss_zugnog(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.get_number():
        if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army" and\
                primary_player.get_faction_given_pos(planet_pos, unit_pos) == "Orks":
            primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
            self.action_object.misc_counter += 1
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not an Orks army unit.")
        if self.action_object.misc_counter >= 2:
            i = 0
            while i < primary_player.count_units_at_planet(planet_pos):
                if primary_player.get_card_given_pos(planet_pos, i).aiming_reticle_color == "blue":
                    primary_player.move_unit_to_planet(planet_pos, i, self.round_number, force=True)
                    i = i - 1
                i = i + 1
            for j in range(primary_player.count_units_at_planet(self.round_number)):
                if primary_player.get_card_given_pos(self.round_number, j).aiming_reticle_color == "blue":
                    primary_player.assign_damage_to_pos(self.round_number, j, 1, rickety_warbuggy=True,
                                                        by_enemy_unit=False)
            self.advance_damage_aiming_reticle()
            self.action_object.misc_counter = 0
            self.action_cleanup()
