async def the_wolf_within(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.get_number():
        if primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Space Wolves"):
            if (planet_pos, unit_pos) != self.action_object.misc_target_unit:
                self.action_object.misc_target_unit = (planet_pos, unit_pos)
                primary_player.increase_attack_of_unit_at_pos(planet_pos, unit_pos, 1, expiration="EOP")
                primary_player.increase_health_of_unit_at_pos(planet_pos, unit_pos, 1, expiration="EOP")
                await self.send_update_message(primary_player.get_name_given_pos(planet_pos, unit_pos) +
                                               " gained +1 ATK and +1 HP!")
                self.action_object.misc_counter = self.action_object.misc_counter + 1
                warlord_count = 0
                for i in range(primary_player.count_units_at_planet(planet_pos)):
                    if primary_player.get_card_type_given_pos(planet_pos, i) == "Warlord" or \
                            primary_player.name_player in \
                            primary_player.get_card_given_pos(planet_pos, i).hit_by_frenzied_wulfen_names:
                        warlord_count += 1
                for i in range(secondary_player.count_units_at_planet(planet_pos)):
                    if secondary_player.get_card_type_given_pos(planet_pos, i) == "Warlord" or \
                            primary_player.name_player in \
                            secondary_player.get_card_given_pos(planet_pos, i).hit_by_frenzied_wulfen_names:
                        warlord_count += 1
                if warlord_count > 1:
                    self.action_object.misc_counter_2 += 1
                if self.action_object.misc_counter > 1:
                    if self.action_object.misc_counter_2 > 1:
                        primary_player.add_resources(1)
                    self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Each unit must be at the same planet.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not a Space Wolves unit.")
