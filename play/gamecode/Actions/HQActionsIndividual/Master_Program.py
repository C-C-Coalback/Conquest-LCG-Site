async def master_program(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if primary_player.get_number() == game_update_string[1]:
        if not self.action_object.chosen_first_card:
            if primary_player.headquarters[unit_pos].check_for_a_trait("Drone", primary_player.etekh_trait):
                if primary_player.sacrifice_card_in_hq(unit_pos):
                    self.action_object.chosen_first_card = True
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not a Drone unit.")
        else:
            if primary_player.get_faction_given_pos(planet_pos, unit_pos) == "Necrons":
                if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                    primary_player.ready_given_pos(planet_pos, unit_pos)
                    primary_player.remove_damage_from_pos(planet_pos, unit_pos, 999, healing=True)
                    self.action_cleanup()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Card is not an army unit.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not a Necrons unit.")
