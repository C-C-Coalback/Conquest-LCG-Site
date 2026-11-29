async def kaerux_erameas(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if chosen_planet != self.round_number:
        if primary_player.check_for_warlord(chosen_planet) == 0 and \
                secondary_player.check_for_warlord(chosen_planet) == 0:
            self.kaerux_erameas_active = True
            self.actions_between_battle = False
            self.p1.has_passed = False
            self.p2.has_passed = False
            self.begin_battle(chosen_planet)
            self.set_battle_initiative()
            if not self.start_battle_deepstrike:
                self.begin_combat_round()
                self.start_ranged_skirmish(chosen_planet)
            self.planet_aiming_reticle_active = True
            self.planet_aiming_reticle_position = self.last_planet_checked_for_battle
            self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Kaerux Erameas cannot target planets with a warlord.")
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Kaerux Erameas cannot target the first planet.")
