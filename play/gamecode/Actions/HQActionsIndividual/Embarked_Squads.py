async def embarked_squads(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.number:
        if primary_player.check_is_unit_at_pos(planet_pos, unit_pos):
            if primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Vehicle") and not \
                    primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Upgrade"):
                primary_player.headquarters[unit_pos].embarked_squads_active = True
                primary_player.headquarters[unit_pos].extra_traits_eor += "Upgrade. Transport."
                await self.send_update_message(primary_player.headquarters[unit_pos].name +
                                               "gained the Embarked Squads effect!")
                primary_player.reset_all_aiming_reticles_play_hq()
                self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is either not a Vehicle or is an Upgrade.")
